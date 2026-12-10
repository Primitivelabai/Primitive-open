import { readFile } from "node:fs/promises";
import { pathToFileURL } from "node:url";

const ID = /^[a-z][a-z0-9-]{0,63}$/;
const object = value => value !== null && typeof value === "object" && !Array.isArray(value);
function exact(value, keys, context) {
  if (!object(value) || Object.keys(value).some(key => !keys.includes(key)) || keys.some(key => !Object.hasOwn(value, key))) {
    throw new Error(`${context}: unexpected or missing fields`);
  }
}

// A publication inventory, not a second holon/identity/permission contract.
export function inspectSeed(manifest) {
  exact(manifest, ["schema", "components"], "manifest");
  if (manifest.schema !== "primitive.genesis-catalog/v1") throw new Error("Unsupported schema");
  if (!Array.isArray(manifest.components) || !manifest.components.length || manifest.components.length > 100) throw new Error("Expected 1–100 components");
  const components = new Map();
  for (const entry of manifest.components) {
    exact(entry, ["id", "description", "status", "source", "dependsOn"], "component");
    if (typeof entry.id !== "string" || !ID.test(entry.id) || components.has(entry.id)) throw new Error("Invalid or duplicate component id");
    if (typeof entry.description !== "string" || !entry.description.trim() || entry.description.length > 300) throw new Error(`${entry.id}: invalid description`);
    if (!["reference", "source-required", "proposed"].includes(entry.status)) throw new Error(`${entry.id}: unsupported status`);
    if (!Array.isArray(entry.dependsOn) || entry.dependsOn.some(id => typeof id !== "string" || !ID.test(id)) || new Set(entry.dependsOn).size !== entry.dependsOn.length) throw new Error(`${entry.id}: invalid dependencies`);
    if (entry.source !== null) {
      exact(entry.source, ["repository", "revision", "path"], entry.id);
      if (!/^https:\/\/github\.com\/Primitivelabai\/[A-Za-z0-9_.-]+$/.test(entry.source.repository)) throw new Error(`${entry.id}: expected public portfolio repository URL`);
      if (!/^[a-f0-9]{40}$/.test(entry.source.revision)) throw new Error(`${entry.id}: source revision must be pinned`);
      if (typeof entry.source.path !== "string" || !/^[A-Za-z0-9_./-]+$/.test(entry.source.path) || entry.source.path.startsWith("/") || entry.source.path.split("/").some(p => !p || p === "." || p === "..")) throw new Error(`${entry.id}: invalid source path`);
    }
    if (entry.status === "reference" && entry.source === null) throw new Error(`${entry.id}: reference needs a pinned source`);
    if (entry.status === "source-required" && entry.source !== null) throw new Error(`${entry.id}: source-required must not claim a located source`);
    components.set(entry.id, entry);
  }
  const visited = new Set(), visiting = new Set(), order = [];
  function visit(id) {
    if (!components.has(id)) throw new Error("Unknown dependency");
    if (visiting.has(id)) throw new Error("Dependency cycle");
    if (visited.has(id)) return;
    visiting.add(id);
    for (const dependency of components.get(id).dependsOn) visit(dependency);
    visiting.delete(id); visited.add(id); order.push(id);
  }
  for (const id of components.keys()) visit(id);
  return {
    schemaValid: true,
    runtimeReady: false,
    execution: "none",
    order,
    references: [...components.values()].filter(x => x.status === "reference").map(x => x.id),
    pending: [...components.values()].filter(x => x.status !== "reference").map(x => ({ id: x.id, status: x.status })),
    limitations: ["Source pins are metadata; repository contents and availability are not fetched or verified.", "No component is installed or started. No grants, keys, ports or paid resources are created.", "Distributed scheduling, secure enrolment and Ohio runtime integration require their own implementation and tests."],
  };
}

if (process.argv[1] && import.meta.url === pathToFileURL(process.argv[1]).href) {
  try {
    if (process.argv.length > 3) throw new Error("Usage: node seed.mjs [catalog.json]");
    const path = process.argv[2] ?? new URL("catalog.json", import.meta.url);
    const bytes = await readFile(path);
    if (bytes.byteLength > 256 * 1024) throw new Error("Catalog exceeds 256 KiB");
    console.log(JSON.stringify(inspectSeed(JSON.parse(bytes.toString("utf8"))), null, 2));
  } catch (error) {
    console.error(`Genesis catalog rejected: ${error.message}`);
    process.exitCode = 1;
  }
}
