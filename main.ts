// news-image-20261127 entry (Node 22, standard library only).
//
// The infographic lives in this repository as entry.png (1024x1024, drawn by
// draw.py with Pillow). This program's only job is to place that exact file
// at the grader's output path. It touches no network and uses no randomness,
// so repeated runs always produce identical bytes.
//
// Local check:
//   mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts

import { copyFileSync, mkdirSync } from 'node:fs';
import { dirname, join } from 'node:path';

const outDir = process.env.MAKEFUN_OUTPUT_DIR ?? '/output';
mkdirSync(outDir, { recursive: true });
copyFileSync(
  new URL('./entry.png', import.meta.url),
  join(outDir, 'entry.png'),
);
