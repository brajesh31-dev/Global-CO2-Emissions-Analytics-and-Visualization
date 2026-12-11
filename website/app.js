'use strict';
const years = Array.from({length:30}, (_,i)=>1990+i);
const economies = [
  {name:'Aster',region:'Fictional North',base:8,slope:-.11},
  {name:'Birch',region:'Fictional North',base:4,slope:.06},
  {name:'Cedar',region:'Fictional South',base:2,slope:.12},
  {name:'Dune',region:'Fictional South',base:5,slope:-.04},
  {name:'Ember',region:'Fictional East',base:3,slope:.16},
  {name:'Fern',region:'Fictional East',base:0,slope:.05}
];
const data = economies.flatMap((e,k)=>years.map((year,i)=>({name:e.name,region:e.region,year,value:(i+k*3)%17===0&&i!==0?null:Math.round((e.base+e.slope*i)*100)/100})));
const el=id=>document.getElementById(id);
const option=(value,label)=>new Option(label,value);
const fmt=v=>v===null?'Unavailable':v.toFixed(2);
const observed=rows=>rows.filter(r=>r.value!==null);
const avg=rows=>{const v=observed(rows);return v.length?v.reduce((s,r)=>s+r.value,0)/v.length:null;};
years.forEach(y=>el('year').add(option(y,y)));
el('year').value='2019';
el('region').add(option('','All regions'));
[...new Set(economies.map(e=>e.region))].sort().forEach(r=>el('region').add(option(r,r)));
for(const id of ['a','b'])economies.forEach(e=>el(id).add(option(e.name,e.name)));
el('b').selectedIndex=1;
function selection(){const q=el('search').value.trim().toLowerCase(),region=el('region').value;return data.filter(r=>(!region||r.region===region)&&r.name.toLowerCase().includes(q));}
function row(table,values){const tr=document.createElement('tr');for(const value of values){const td=document.createElement('td');td.textContent=value;tr.append(td);}table.append(tr);}
function render(){
  const year=Number(el('year').value), subset=selection(), annual=subset.filter(r=>r.year===year), valid=observed(annual);
  el('count').textContent=valid.length;el('mean').textContent=fmt(avg(annual));el('coverage').textContent=annual.length?Math.round(100*valid.length/annual.length)+'%':'—';
  el('rows').replaceChildren();for(const r of [...annual].sort((a,b)=>(b.value??-1)-(a.value??-1)||a.name.localeCompare(b.name)))row(el('rows'),[r.name,r.region,fmt(r.value)]);
  el('status').textContent=valid.length+' observed of '+annual.length+' matching fictional economies in '+year+'.';
  el('export').disabled=!annual.length;
  el('trend-table').replaceChildren();
  const series=years.map(y=>{const r=subset.filter(v=>v.year===y);const m=avg(r);row(el('trend-table'),[y,fmt(m),observed(r).length]);return m;});
  const chart=el('chart');chart.replaceChildren();
  const ns='http://www.w3.org/2000/svg',svg=document.createElementNS(ns,'svg');svg.setAttribute('viewBox','0 0 640 180');svg.setAttribute('aria-hidden','true');
  const max=Math.max(1,...series.filter(v=>v!==null));let prev=null;
  series.forEach((v,i)=>{if(v===null){prev=null;return;}const pt=[12+i*616/29,165-v/max*145];if(prev){const l=document.createElementNS(ns,'line');for(const [k,n] of Object.entries({x1:prev[0],y1:prev[1],x2:pt[0],y2:pt[1],stroke:'#79e8b7','stroke-width':3}))l.setAttribute(k,n);svg.append(l);}prev=pt;});
  chart.append(svg);if(!series.some(v=>v!==null))chart.append('No matching observations.');
  const a=data.find(r=>r.name===el('a').value&&r.year===year),b=data.find(r=>r.name===el('b').value&&r.year===year);
  el('comparison').textContent=year+': '+a.name+' — '+fmt(a.value)+'; '+b.name+' — '+fmt(b.value)+(a.value!==null&&b.value!==null?'; difference (A − B): '+fmt(a.value-b.value):'; difference unavailable');
}
for(const id of ['year','region','a','b'])el(id).addEventListener('change',render);
el('search').addEventListener('input',render);
el('export').addEventListener('click',()=>{const rows=selection().filter(r=>r.year===Number(el('year').value));const csv=['fictional_economy,fictional_region,year,synthetic_per_capita',...rows.map(r=>[r.name,r.region,r.year,r.value??''].join(','))].join('\n');const url=URL.createObjectURL(new Blob([csv],{type:'text/csv;charset=utf-8'}));const a=document.createElement('a');a.href=url;a.download='fictional-emissions-demo.csv';a.click();setTimeout(()=>URL.revokeObjectURL(url),1000);});
render();
