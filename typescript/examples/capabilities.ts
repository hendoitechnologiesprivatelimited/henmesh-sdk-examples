/**
 * Problem: TypeScript example for `capabilities` (HENMESH 0.2.1).
 * Screening only — not certification CFD/FEA.
 */
import { writeFileSync, mkdirSync } from "node:fs";
import { dirname, join } from "node:path";
import { fileURLToPath } from "node:url";
import { Client } from "@hendoi/henmesh";

const __dirname = dirname(fileURLToPath(import.meta.url));
const RESULTS = join(__dirname, "..", "..", "results");
mkdirSync(RESULTS, { recursive: true });

async function main(): Promise<void> {
  const client = new Client({ apiKey: process.env.HENMESH_API_KEY ?? "offline-mock-key" });
  let out: Record<string, unknown>;
  try {
    out = (await (client as any).capabilities()) as Record<string, unknown>;
  } catch (e) {
    const err = e as Error;
    out = { mock: true, method: "capabilities", message: err.message };
  }
  writeFileSync(join(RESULTS, "capabilities_ts.json"), JSON.stringify(out, null, 2));
}

void main();
