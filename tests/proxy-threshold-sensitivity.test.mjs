import test from "node:test";
import assert from "node:assert/strict";
import {summarize} from "../scripts/proxy-threshold-sensitivity.mjs";
const header="resolution,intrinsic_fwhm_km_s,line_depth,line_count,exact_to_proxy_ratio";
test("threshold equality is inclusive and denominators are retained",()=>{
 const r=summarize(header+"\n40000,1,.2,20,2\n60000,1,.2,20,1.5\n40000,5,.2,20,.9");
 assert.equal(r.total.n,3);
 assert.equal(r.total.counts["2"],1);
 assert.equal(r.total.counts["1.5"],2);
 assert.equal(r.by_intrinsic_fwhm["1"].n,2);
 assert.equal(r.by_intrinsic_fwhm["5"].counts["1"],0);
});
test("invalid and duplicate scenarios fail",()=>{
 assert.throws(()=>summarize(header+"\n40000,1,.2,20,NaN"));
 assert.throws(()=>summarize(header+"\n40000,1,.2,20,2\n40000,1,.2,20,2"));
});
