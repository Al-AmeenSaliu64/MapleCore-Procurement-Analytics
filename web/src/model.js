const scenarios = {
  "Business Weighted":["Overall_Score_Weighted","Rank_Weighted",[25,15,35,25]],
  "Equal Weighted":["Overall_Score_Equal","Rank_Equal",[25,25,25,25]],
  "Cost Focused":["Score_Cost_Focused","Rank_Cost_Focused",[50,20,15,15]],
  "Operations Focused":["Score_Operations_Focused","Rank_Operations_Focused",[15,20,40,25]]
};
function filtered(rows,f,omit=""){
  return rows.filter(r=>["supplier","category","status","compliance"].every(k=>k===omit||!f[k]||r[k]===f[k]) &&
    (!f.year||r.date.startsWith(f.year)) && (!f.month||r.date.startsWith(f.month)) &&
    (!f.start||r.date>=f.start)&&(!f.end||r.date<=f.end)&&(!f.search||r.id.toLowerCase().includes(f.search.trim().toLowerCase())));
}
const ratio=(n,d)=>d?100*n/d:null;
function aggregate(rows){
  let orig=0,neg=0,days=0,kd=0,kq=0,qty=0,bad=0,yes=0;
  for(const r of rows){
    orig+=r.qty*r.unit;neg+=r.qty*r.deal;
    if(r.days!==null){kd++;days+=r.days}
    if(r.defects!==null){kq++;bad+=r.defects;qty+=r.qty}
    if(r.compliance==="Yes")yes++;
  }
  return {n:rows.length,orig,neg,save:orig-neg,rate:ratio(orig-neg,orig),days:kd?days/kd:null,defect:ratio(bad,qty),compliance:ratio(yes,rows.length),kd,kq};
}
function groups(rows,key){
  const map=new Map();
  for(const r of rows){let v=key==="month"?r.date.slice(0,7):r[key];if(!map.has(v))map.set(v,[]);map.get(v).push(r)}
  return Array.from(map,([name,items])=>({name,...aggregate(items)})).sort((a,b)=>a.name.localeCompare(b.name));
}
function categoryMetrics(rows,f,category){
  const pool=filtered(rows,f,"category"), a=aggregate(pool.filter(r=>r.category===category)), company=aggregate(pool);
  const suppliers=groups(filtered(rows,{...f,category},"supplier"),"supplier").sort((a,b)=>b.orig-a.orig);
  const total=suppliers.reduce((n,s)=>n+s.orig,0);
  return {...a,name:category,benchmark:company.rate,gap:a.rate==null||company.rate==null?null:a.rate-company.rate,share:ratio(a.orig,company.orig),leader:suppliers[0]?.name,concentration:ratio(suppliers[0]?.orig||0,total)};
}
if(typeof module!=="undefined")module.exports={aggregate,filtered,groups,categoryMetrics,scenarios,ratio};
