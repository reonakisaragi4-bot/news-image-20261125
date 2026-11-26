import { spawnSync } from "node:child_process";
import { existsSync } from "node:fs";
import { dirname, join } from "node:path";
import { fileURLToPath } from "node:url";

const here = dirname(fileURLToPath(import.meta.url));
const outDir = process.env.MAKEFUN_OUTPUT_DIR || "/output";
const script = join(here, "draw_poster.py");
const target = join(outDir, "entry.png");

if (!existsSync(script)) {
  console.error("draw_poster.py missing next to main.ts");
  process.exit(1);
}

const run = spawnSync("python3", [script], {
  cwd: here,
  stdio: "inherit",
  env: { ...process.env, MAKEFUN_OUTPUT_DIR: outDir },
});

if (run.status !== 0) {
  console.error("draw_poster.py failed with status", run.status);
  process.exit(run.status ?? 1);
}

if (!existsSync(target)) {
  console.error("draw_poster.py finished but", target, "is missing");
  process.exit(1);
}
