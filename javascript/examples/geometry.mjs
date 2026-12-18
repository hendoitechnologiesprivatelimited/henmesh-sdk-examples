/**
 * Problem: Demonstrate `geometry` for HENMESH screening (not certification).
 * Inputs: SI units unless noted. Set HENMESH_API_KEY in environment.
 * Steps: instantiate Client → call `geometry` → write results/../results/geometry.json
 * Trust/HOLD: inspect decisionGate and holdCodes in the JSON response.
 */
import { writeFileSync, mkdirSync } from "node:fs";
import { dirname, join } from "node:path";
import { fileURLToPath } from "node:url";
import { Client } from "@hendoi/henmesh";

const __dirname = dirname(fileURLToPath(import.meta.url));
const RESULTS = join(__dirname, "..", "..", "results");
mkdirSync(RESULTS, { recursive: true });

const client = new Client({ apiKey: process.env.HENMESH_API_KEY || "offline-mock-key" });

async function main() {
  let out;
  try {
    out = await client.geometry();
  } catch (e) {
    out = { mock: true, method: "geometry", message: String(e.message || e) };
  }
  writeFileSync(join(RESULTS, "geometry.json"), JSON.stringify(out, null, 2));
}

main();
