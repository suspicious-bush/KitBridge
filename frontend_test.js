// Unit tests for actual page handlers with simulated DOM; not a visual browser test.
const fs=require('fs'),vm=require('vm'),assert=require('assert');
const html=fs.readFileSync('index.html','utf8'), code=html.match(/<script>([\s\S]*?)<\/script>/)[1];
const nodes=new Map(); const get=id=>{if(!nodes.has(id))nodes.set(id,{innerHTML:'',textContent:'',disabled:false,value:id==='start'?'2027-02-01':id==='end'?'2027-02-07':'0'});return nodes.get(id)};
let blob,clicked=false,payload;
const scenario={students:[{id:0,size:'M',budget:200}],items:[{id:0,type:0,size:'M',price:10}]};
const result={affordable:1,savings:90,borrowed:1,optimal:true,rows:[{...scenario.students[0],cost:140,borrowed:scenario.items}],comparison:{first:{affordable:1,savings:90,borrowed:1},cost:{affordable:1,savings:90,borrowed:1},fair:{affordable:1,savings:90,borrowed:1}}};
const ctx={document:{querySelectorAll:()=>[],getElementById:get,createElement:()=>({click(){clicked=true}})},Blob,URL:{createObjectURL(b){blob=b;return 'blob:test'},revokeObjectURL(){}},setTimeout,fetch:async(url,opts)=>{if(opts)payload=JSON.parse(opts.body);return {ok:true,json:async()=>url==='/scenario'?scenario:url==='/reservations'?[]:result}}};
vm.createContext(ctx);vm.runInContext(code,ctx);
(async()=>{await new Promise(r=>setImmediate(r));await get('run').onclick();assert(get('metrics').textContent.includes('1/1'));assert(!get('export').disabled);get('export').onclick();const csv=await blob.text();assert(clicked);assert.equal(csv.split('\n').length,5);assert(csv.includes('Demo,exact,1,1,90,1,true'));get('download-plan').onclick();const plans=await blob.text();assert(plans.includes('Shortfall GBP'));assert.equal(plans.split('\n').length,2);get('start').onchange();assert(get('export').disabled&&get('reserve').disabled);assert.equal(get('student').innerHTML,'');
ctx.fetch=async()=>({ok:false,json:async()=>({error:'Invalid dates or inventory data'})});await get('run').onclick();assert.equal(get('status').textContent,'Invalid dates or inventory data');assert(!get('run').disabled);
console.log('PASS: handler rendering, CSV generation, invalidation and request error recovery (simulated DOM only)');})().catch(e=>{console.error(e);process.exitCode=1});
