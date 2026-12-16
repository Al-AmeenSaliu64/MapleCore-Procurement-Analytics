const assert=require("node:assert/strict"),fs=require("node:fs"),path=require("node:path");
const root=path.resolve(__dirname,".."),{aggregate,groups,filtered,categoryMetrics,scenarios}=require("../src/model.js"),v=require("./validation.json");
const html=fs.readFileSync(path.join(root,"dist/index.html"),"utf8"),[rows,profiles]=JSON.parse(html.match(/id="dataset" type="application\/json">([\s\S]*?)<\/script>/)[1]);
const near=(a,b)=>assert.ok(Math.abs(a-b)<1e-7,a+" != "+b);
function metrics(a,b){for(const [k,key,scale] of [["n","orders",1],["orig","original_po_value",100],["neg","negotiated_po_value",100],["save","negotiated_savings",100],["rate","savings_rate_pct",1],["days","avg_delivery_days",1],["defect","defect_rate_pct",1],["compliance","compliance_rate_pct",1],["kd","known_delivery",1],["kq","known_quality",1]])near(a[k]/scale,b[key])}
metrics(aggregate(rows),v.overall);
for(const [key,b] of Object.entries(v.supplier_metrics))metrics(aggregate(filtered(rows,{supplier:key.replaceAll("_"," ")})),b);
for(const [category,b] of Object.entries(v.categories)){const a=categoryMetrics(rows,{category},category);metrics(a,b);near(a.share,b.share_pct);near(a.gap,b.savings_rate_gap_pp);near(a.concentration,b.leading_supplier_share_pct);assert.equal(a.leader,b.leading_supplier.replaceAll("_"," "))}
for(const fixture of v.historical_assessment){let p=profiles.find(p=>p.Supplier===fixture.Supplier.replaceAll("_"," "));for(const [k,val] of Object.entries(fixture))assert.equal(p[k],typeof val==="string"?val.replaceAll("_"," "):val)}
assert.equal(new Set(rows.map(r=>r.id)).size,v.unique_po_ids);assert.equal(rows.filter(r=>!r.delivery).length,v.missing_delivery);assert.equal(rows.filter(r=>r.defects===null).length,v.missing_defects);assert.equal(rows.find(r=>r.id==="PO-00101").days,null);
for(const [s,n] of Object.entries(v.statuses))assert.equal(filtered(rows,{status:s}).length,n);
assert.equal(filtered(rows,{month:"2024-01"}).length,v.january_2024_orders);const dates=rows.map(r=>r.date).sort();assert.equal(dates[0],v.first_order);assert.equal(dates.at(-1),v.last_order);
for(const k of ["supplier","category","status","compliance"]){let r=rows[0];assert.ok(filtered(rows,{[k]:r[k]}).every(v=>v[k]===r[k]))}
assert.equal(filtered(rows,{start:"2024-01-01",end:"2024-01-01",year:"2024"}).length,2);assert.equal(filtered(rows,{search:"po-00101"}).length,1);assert.equal(aggregate([]).rate,null);
let zero=rows.find(r=>r.defects===0),missing=rows.find(r=>r.defects===null);assert.equal(aggregate([zero,missing]).defect,0);assert.equal(aggregate([missing]).defect,null);
for(const [s,[score,rank]] of Object.entries(scenarios)){assert.equal(profiles.find(p=>p.Supplier==="Alpha Inc")[rank],1);assert.equal(profiles.find(p=>p.Supplier==="Delta Logistics")[rank],5)}
console.log("PASS: financial totals, all supplier and category fixtures, profiles and scenario ranks, dates, status counts, all filters, missing and known-zero values, corrected order and empty denominators.");
