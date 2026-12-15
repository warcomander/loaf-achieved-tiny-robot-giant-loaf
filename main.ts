// Tiny robot, giant lopsided loaf: copies the committed entry.png to the
// output directory. Node.js standard library only; deterministic.
import { copyFileSync, existsSync, mkdirSync, statSync } from "node:fs";
import { dirname, join } from "node:path";
import { fileURLToPath } from "node:url";

const here = dirname(fileURLToPath(import.meta.url));
const src = join(here, "entry.png");
const outDir = process.env.MAKEFUN_OUTPUT_DIR || "/output";
const dst = join(outDir, "entry.png");
const MAX_BYTES = 1_048_576;

if (!existsSync(src)) throw new Error(`entry.png missing next to main.ts: ${src}`);
const size = statSync(src).size;
if (size > MAX_BYTES) throw new Error(`entry.png is ${size} bytes, over ${MAX_BYTES}`);
mkdirSync(outDir, { recursive: true });
copyFileSync(src, dst);
console.log(`wrote ${dst} (${size} bytes)`);
