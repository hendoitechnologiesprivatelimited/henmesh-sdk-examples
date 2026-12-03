/**
 * Problem: Demonstrate `mesh2dQuality` for HENMESH screening (not certification).
 * Inputs: SI units unless noted. Set HENMESH_API_KEY in environment.
 * Steps: instantiate Client → call `mesh2dQuality` → write results/../results/mesh_2d_quality.json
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
    out = await client.mesh2dQuality();
  } catch (e) {
    out = { mock: true, method: "mesh2dQuality", message: String(e.message || e) };
  }
  writeFileSync(join(RESULTS, "mesh_2d_quality.json"), JSON.stringify(out, null, 2));
}

main();
