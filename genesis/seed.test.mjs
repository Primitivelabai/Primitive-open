import test from "node:test";
import assert from "node:assert/strict";
import { readFile } from "node:fs/promises";
import { inspectSeed } from "./seed.mjs";

const fixture = () => ({ schema: "primitive.genesis-catalog/v1", components: [
  { id: "keys", description: "Broker integration", status: "source-required", source: null, dependsOn: [] },
  { id: "runtime", description: "Execution adapter", status: "proposed", source: null, dependsOn: ["keys"] },
] });
test("orders dependencies without claiming runtime readiness", () => {
  const result = inspectSeed(fixture());
  assert.deepEqual(result.order, ["keys", "runtime"]); assert.equal(result.runtimeReady, false); assert.equal(result.execution, "none");
});
for (const [name, mutate] of [
  ["unknown schema", m => m.schema = "v2"],
  ["unknown field", m => m.secret = "fixture-only"],
  ["empty catalog", m => m.components = []],
  ["duplicate id", m => m.components[1].id = "keys"],
  ["unknown dependency", m => m.components[1].dependsOn = ["absent"]],
  ["cycle", m => m.components[0].dependsOn = ["runtime"]],
  ["self dependency", m => m.components[0].dependsOn = ["keys"]],
  ["duplicate dependency", m => m.components[1].dependsOn = ["keys", "keys"]],
  ["unverified ready claim", m => m.components[0].status = "ready"],
  ["unpinned reference", m => m.components[0].status = "reference"],
  ["extra component field", m => m.components[0].token = "fixture-only"],
]) test(`rejects ${name}`, () => {const m=fixture();mutate(m);assert.throws(()=>inspectSeed(m));});
test("only a pinned public reference with a relative path is accepted", () => {
  const m=fixture(); const entry=m.components[0]; entry.status="reference";
  entry.source={repository:"https://github.com/Primitivelabai/Primitive-open",revision:"a".repeat(40),path:"agentproof"};
  assert.deepEqual(inspectSeed(m).references,["keys"]);
  for(const path of ["../private", "/etc", "agentproof/../x", "agentproof//x", "C:\\private"]) {entry.source.path=path;assert.throws(()=>inspectSeed(m));}
  entry.source.path="agentproof";entry.source.revision="main";assert.throws(()=>inspectSeed(m));
  entry.source.revision="a".repeat(40);entry.source.repository="https://user:password@github.com/Primitivelabai/Primitive-open";assert.throws(()=>inspectSeed(m));
});
test("the shipped catalog names the clarified holon extensions and runtime components", async () => {
  const catalog=JSON.parse(await readFile(new URL("catalog.json",import.meta.url),"utf8"));
  const result=inspectSeed(catalog);
  for(const id of ["keys","labs","paper","restills-runtime","taste-lab","distributed-holon-ohio"]) assert.ok(result.order.includes(id));
  assert.equal(result.runtimeReady,false);
  assert.ok(!result.order.includes("extension-holon"));
});
