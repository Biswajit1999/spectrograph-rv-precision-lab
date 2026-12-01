// Threshold sensitivity of the archived synthetic proxy audit.
import { readFileSync } from "node:fs";
import {pathToFileURL} from "node:url";
export function summarize(text) {
 const [header,...lines]=text.trim().split(/\r?\n/);
 const keys=header.split(",");
 for(const k of ["resolution","intrinsic_fwhm_km_s","line_depth","line_count","exact_to_proxy_ratio"])if(!keys.includes(k))throw new Error("Missing "+k);
 const rows=lines.map(line=>{const v=line.split(",");if(v.length!==keys.length)throw new Error("Invalid row");return Object.fromEntries(keys.map((k,i)=>[k,v[i]]));});
 if(!rows.length||rows.some(r=>!(Number(r.exact_to_proxy_ratio)>0)||!Number.isFinite(Number(r.exact_to_proxy_ratio))))throw new Error("Invalid ratios");
 const identity=r=>[r.resolution,r.intrinsic_fwhm_km_s,r.line_depth,r.line_count].join("/");
 if(new Set(rows.map(identity)).size!==rows.length)throw new Error("Duplicate scenario");
 const counts=sample=>({n:sample.length,counts:Object.fromEntries([1,1.25,1.5,2,2.5,3].map(t=>[String(t),sample.filter(r=>Number(r.exact_to_proxy_ratio)>=t).length]))});
 return {total:counts(rows),by_intrinsic_fwhm:Object.fromEntries([...new Set(rows.map(r=>r.intrinsic_fwhm_km_s))].map(w=>[w,counts(rows.filter(r=>r.intrinsic_fwhm_km_s===w))]))};
}
if(process.argv[1]&&import.meta.url===pathToFileURL(process.argv[1]).href)console.log(JSON.stringify(summarize(readFileSync(new URL("../research/results/proxy-audit.csv",import.meta.url),"utf8")),null,2));
