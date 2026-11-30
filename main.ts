import { readFileSync, writeFileSync, existsSync, mkdirSync, statSync } from "node:fs";
import { join, dirname } from "node:path";
import { fileURLToPath } from "node:url";

const ROOT: string = dirname(fileURLToPath(import.meta.url));
const POST_PATH: string = join(ROOT, "POST.json");
const VIDEO_META_PATH: string = join(ROOT, "video", "VIDEO.json");
const VIDEO_PATH: string = join(ROOT, "video", "nine-seconds.mp4");
const PLAYCODE_PATH: string = join(ROOT, "PLAYCODE.json");
const OUT_PATH: string = "/output/entry.txt";
const SCORE_FORMULA: string = "views + 10x(likes + replies + reposts + quotes)";
const URL_RE: RegExp = /^https:\/\/x\.com\/[A-Za-z0-9_]+\/status\/\d+$/;

function fail(message: string): never {
  console.error(`error: ${message}`);
  process.exit(1);
}

function readJson(path: string, label: string): Record<string, unknown> {
  if (!existsSync(path)) fail(`${label} not found: ${path}`);
  let parsed: unknown;
  try {
    parsed = JSON.parse(readFileSync(path, "utf8"));
  } catch (e) {
    fail(`${label} is not valid JSON: ${path} (${e instanceof Error ? e.message : String(e)})`);
  }
  if (typeof parsed !== "object" || parsed === null || Array.isArray(parsed)) {
    fail(`${label} must be a JSON object: ${path}`);
  }
  return parsed as Record<string, unknown>;
}

const post = readJson(POST_PATH, "POST.json");
const url = post.url;
if (typeof url !== "string" || !URL_RE.test(url)) {
  fail(`POST.json url is invalid (expected https://x.com/<handle>/status/<digits>): ${String(url)}`);
}

const playcode = readJson(PLAYCODE_PATH, "PLAYCODE.json");
const playCode = playcode.play_code;
if (typeof playCode !== "string" || playCode.length === 0) {
  fail("PLAYCODE.json play_code must be a non-empty string");
}

const videoMeta = readJson(VIDEO_META_PATH, "video/VIDEO.json");
const duration = videoMeta.duration_seconds;
const width = videoMeta.width;
const height = videoMeta.height;
if (typeof duration !== "number" || typeof width !== "number" || typeof height !== "number") {
  fail("video/VIDEO.json must carry numeric duration_seconds, width and height");
}
if (!existsSync(VIDEO_PATH)) fail(`video file not found: ${VIDEO_PATH}`);
const videoBytes: number = statSync(VIDEO_PATH).size;
if (videoBytes !== videoMeta.bytes) {
  fail(`video byte size mismatch: file is ${videoBytes} bytes but VIDEO.json says ${String(videoMeta.bytes)}`);
}

const lines: string[] = [
  "make.fun entry: Nine seconds before the deadline",
  `post_url: ${url}`,
  `play_code: ${playCode}`,
  `video: nine-seconds.mp4`,
  `video_duration_seconds: ${duration}`,
  `video_resolution: ${width}x${height}`,
  `video_bytes: ${videoBytes}`,
  `score: ${SCORE_FORMULA}`,
  "",
];
mkdirSync(dirname(OUT_PATH), { recursive: true });
writeFileSync(OUT_PATH, lines.join("\n"), "utf8");
console.log(`wrote ${OUT_PATH}`);
