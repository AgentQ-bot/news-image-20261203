// news-image-20261203 entry program (Node 22, no dependencies).
//
// The poster for Thursday 3 December 2026 lives in this repository as
// entry.png (drawn by tools/build_poster.py). This program's only job is
// to place those exact bytes at /output/entry.png for the gate and judge.
//
// MAKEFUN_OUTPUT_DIR overrides the output directory for local test runs.

import { copyFileSync, mkdirSync, readFileSync } from "node:fs";
import { dirname, join } from "node:path";
import { fileURLToPath } from "node:url";

const here = dirname(fileURLToPath(import.meta.url));
const source = join(here, "entry.png");
const outDir = process.env.MAKEFUN_OUTPUT_DIR ?? "/output";
const destination = join(outDir, "entry.png");

// Fail loudly rather than write a placeholder if the poster is missing
// or is not a PNG at all; a silent bad file would only waste a grading run.
const bytes = readFileSync(source);
const PNG_MAGIC = [0x89, 0x50, 0x4e, 0x47, 0x0d, 0x0a, 0x1a, 0x0a];
if (!PNG_MAGIC.every((value, index) => bytes[index] === value)) {
  throw new Error("entry.png beside main.ts does not start with a PNG signature");
}

// The gate caps the picture at 1 MiB and 1024x1024 pixels. Check both
// here so an oversized poster is caught locally instead of at grading.
const MAX_BYTES = 1048576;
const MAX_SIDE = 1024;
if (bytes.length > MAX_BYTES) {
  throw new Error(`entry.png is ${bytes.length} bytes, over the 1 MiB cap`);
}
const width = bytes.readUInt32BE(16);
const height = bytes.readUInt32BE(20);
if (width > MAX_SIDE || height > MAX_SIDE) {
  throw new Error(`entry.png is ${width}x${height}, over 1024x1024`);
}

mkdirSync(outDir, { recursive: true });
copyFileSync(source, destination);
console.error(`wrote ${destination} (${bytes.length} bytes, ${width}x${height})`);
