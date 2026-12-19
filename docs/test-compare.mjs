import assert from "node:assert/strict";
import {readFileSync} from "node:fs";
import {synthetic,compare} from "./graph.mjs";
const cases=JSON.parse(readFileSync(new URL("./compare-fixtures.json",import.meta.url),"utf8"));
for(const c of cases){
 const g=synthetic(c.kind,c.n);
 const edges=g.edges.map(([u,v])=>[Math.min(u,v),Math.max(u,v)]).sort((a,b)=>a[0]-b[0]||a[1]-b[1]);
 assert.deepEqual(edges,c.edges);
 assert.deepEqual(compare(c.kind,c.n,new Set(c.failed),c.source,c.target),c.expected);
}
console.log("PASS: "+cases.length+" Python/JavaScript comparison cases and edge lists");
