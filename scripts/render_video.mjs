#!/usr/bin/env node
/**
 * render_video.mjs — Standalone HTML -> MP4 renderer for saas-3d-studio.
 *
 * Drives any page exposing `window.renderAt(t)` and `window.TOTAL` frame-by-frame
 * using Chrome/Chromium + puppeteer-core, piping raw PNG frames directly into FFmpeg.
 *
 * Usage:
 *   node scripts/render_video.mjs examples/acme-flow/index.html out/demo.mp4 --fps 30 --width 1920 --height 1080
 *   node scripts/render_video.mjs page.html out/demo.mp4 --fps 30 --crf 20 --from 0 --to 15 --audio mix.wav
 */

import { spawn } from "node:child_process";
import fs from "node:fs";
import path from "node:path";
import { createRequire } from "node:module";
import { pathToFileURL } from "node:url";

const require = createRequire(import.meta.url);

function loadPuppeteer() {
  for (const name of ["puppeteer-core", "puppeteer"]) {
    try {
      return require(name);
    } catch {}
  }
  // Fallback to global npm root on Windows/macOS/Linux
  const { execSync } = require("node:child_process");
  const globalRoot = execSync("npm root -g", { encoding: "utf8" }).trim();
  for (const name of ["puppeteer-core", "puppeteer"]) {
    const p = path.join(globalRoot, name);
    if (fs.existsSync(p)) return require(p);
  }
  throw new Error("Could not find puppeteer-core or puppeteer. Install with: npm i -g puppeteer-core");
}

function findChrome() {
  if (process.env.CHROME && fs.existsSync(process.env.CHROME)) return process.env.CHROME;
  const candidates = [
    "C:\\Program Files\\Google\\Chrome\\Application\\chrome.exe",
    "C:\\Program Files (x86)\\Google\\Chrome\\Application\\chrome.exe",
    "C:\\Program Files\\Microsoft\\Edge\\Application\\msedge.exe",
    "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome",
    "/usr/bin/google-chrome",
    "/usr/bin/chromium",
    "/usr/bin/chromium-browser",
  ];
  for (const c of candidates) {
    if (fs.existsSync(c)) return c;
  }
  return undefined;
}

function parseArgs(argv) {
  const pos = [];
  const opts = { fps: 30, width: 1920, height: 1080, crf: 21, from: 0, to: null, audio: null };
  for (let i = 0; i < argv.length; i++) {
    const a = argv[i];
    if (a.startsWith("--")) {
      const k = a.slice(2);
      opts[k] = argv[++i];
    } else {
      pos.push(a);
    }
  }
  return {
    input: pos[0],
    output: pos[1],
    fps: Number(opts.fps),
    width: Number(opts.width),
    height: Number(opts.height),
    crf: Number(opts.crf),
    from: Number(opts.from),
    to: opts.to !== null ? Number(opts.to) : null,
    audio: opts.audio || null,
  };
}

async function main() {
  const args = parseArgs(process.argv.slice(2));
  if (!args.input || !args.output) {
    console.error("Usage: node render_video.mjs <input.html> <output.mp4> [--fps 30] [--width 1920] [--height 1080] [--crf 21] [--audio file]");
    process.exit(1);
  }

  const absIn = path.resolve(args.input);
  const absOut = path.resolve(args.output);
  fs.mkdirSync(path.dirname(absOut), { recursive: true });

  const puppeteer = loadPuppeteer();
  const executablePath = findChrome();
  if (!executablePath) throw new Error("No Chrome/Edge found. Set CHROME=/path/to/chrome.");

  console.log(`Launching browser: ${executablePath}`);
  const browser = await puppeteer.launch({
    executablePath,
    headless: "new",
    args: [
      "--no-sandbox",
      "--disable-setuid-sandbox",
      "--disable-dev-shm-usage",
      "--use-gl=angle",
      "--use-angle=swiftshader-webgl",
      "--enable-unsafe-swiftshader",
      "--ignore-gpu-blocklist",
      `--window-size=${args.width},${args.height}`,
    ],
  });

  const page = await browser.newPage();
  await page.setViewport({ width: args.width, height: args.height, deviceScaleFactor: 1 });
  page.on("pageerror", (e) => console.error("[PAGE ERROR]", e.message));

  const url = `${pathToFileURL(absIn).href}?render=1`;
  console.log(`Loading: ${url}`);
  await page.goto(url, { waitUntil: "networkidle0", timeout: 60000 });
  await page.waitForFunction(() => window.ready === true && typeof window.renderAt === "function", { timeout: 30000 });

  const meta = await page.evaluate(() => ({ total: window.TOTAL, events: window.EVENTS || [] }));
  const tStart = args.from;
  const tEnd = args.to !== null ? args.to : meta.total;
  const totalFrames = Math.round((tEnd - tStart) * args.fps);
  console.log(`Rendering ${totalFrames} frames (${tStart}s -> ${tEnd}s @ ${args.fps}fps, ${args.width}x${args.height})...`);

  // Dump events JSON next to output for audio sync
  const eventsPath = absOut.replace(/\.mp4$/i, ".events.json");
  fs.writeFileSync(eventsPath, JSON.stringify(meta.events, null, 2));

  const ffArgs = [
    "-y",
    "-f", "image2pipe",
    "-vcodec", "png",
    "-framerate", String(args.fps),
    "-i", "-",
  ];
  if (args.audio) {
    ffArgs.push("-i", path.resolve(args.audio), "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-shortest");
  }
  ffArgs.push(
    "-c:v", "libx264",
    "-preset", "medium",
    "-crf", String(args.crf),
    "-pix_fmt", "yuv420p",
    "-movflags", "+faststart",
    absOut,
  );

  const ff = spawn("ffmpeg", ffArgs, { stdio: ["pipe", "inherit", "inherit"] });
  const ffDone = new Promise((resolve, reject) => {
    ff.on("error", reject);
    ff.on("close", (code) => (code === 0 ? resolve() : reject(new Error(`ffmpeg exited ${code}`))));
  });

  const t0 = Date.now();
  for (let i = 0; i < totalFrames; i++) {
    const t = tStart + i / args.fps;
    await page.evaluate((sec) => window.renderAt(sec), t);
    const png = await page.screenshot({ type: "png", omitBackground: false });
    if (!ff.stdin.write(png)) {
      await new Promise((r) => ff.stdin.once("drain", r));
    }
    if ((i + 1) % 30 === 0 || i + 1 === totalFrames) {
      const elapsed = ((Date.now() - t0) / 1000).toFixed(1);
      process.stdout.write(`\r  Frame ${i + 1}/${totalFrames} (${((i + 1) / totalFrames * 100).toFixed(0)}%) — ${elapsed}s`);
    }
  }
  process.stdout.write("\n");
  ff.stdin.end();
  await ffDone;
  await browser.close();

  const sizeMb = (fs.statSync(absOut).size / (1024 * 1024)).toFixed(2);
  console.log(`Done: ${absOut} (${sizeMb} MB)`);
  console.log(`Events: ${eventsPath}`);
}

main().catch((err) => {
  console.error(err);
  process.exit(1);
});
