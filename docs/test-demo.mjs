import assert from "node:assert/strict";
import {readFileSync} from "node:fs";
import {synthetic,experiment} from "./graph.mjs";
const cases=JSON.parse(readFileSync(new URL("./fixtures.json",import.meta.url),"utf8"));
for(const c of cases)assert.deepEqual(experiment(synthetic(c.kind,c.n),new Set(c.failed),c.source,c.target),c.expected);
console.log("PASS: "+cases.length+" Python/JavaScript fixture cases");
