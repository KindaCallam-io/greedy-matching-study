const assert=require("assert/strict");
const str=require("fs").readFileSync('index.html','utf8').split('<script>')[1].split('</script>')[0];
function make(){return {children:[],attrs:{},style:{},append(el){this.children.push(el)},setAttribute(k,v){this.attrs[k]=v},replaceChildren(){this.children=[]}}}
let dict={}; const get=x=>dict[x]??=make();
const document={getElementById:get,createElement:make};
const data=JSON.parse(str.split('const data=')[1].split('\n')[0].replace(/;$/,''));
const fs=require('fs');
let previous;
for(const [key,name] of [['A','unsat'],['B','sat']]){
 const f=data[key];
 assert.deepEqual(f,JSON.parse(fs.readFileSync('examples/'+name+'.json','utf8')));
 const kept=new Set(f.blocking_triple.flatMap(i=>f.edges[i]));
 const restricted=f.edges.filter(e=>e.every(x=>kept.has(x)));
 assert.equal(kept.size,70);
 assert.equal(restricted.length,3);
 if(previous)assert.deepEqual(restricted,previous);
 previous=restricted;
}
eval(str);
let seen=0
for (const [k,len] of [['A',16],['B',18]])for(const [scope,n] of [['full',len],['local',2]]){
 get(k).onclick();get(scope).onclick();
 assert.equal(get(k).attrs['aria-pressed'],'true');
 assert.equal(get(scope).attrs['aria-pressed'],'true');
 for(let i=0;i<n;i++){
  assert.equal(get('number').textContent,'Matching '+(i+1)+' of '+n)
  const cells=get('board').children.flatMap(el=>el.children)
  assert.equal(cells.length,144);
  assert.equal(cells.filter(el=>el.className==='taken').length,scope==='local'?(i+1)*24:k==='B'&&i<2?96:144)
  assert.equal(cells.filter(el=>el.className==='skip').length,scope==='local'?74:0)
  const f=data[k], [e,a,b]=f.blocking_triple;
  const chosen=scope==='local'?[[e],[a,b]][i]:[...f.maximal_matchings].sort((x,y)=>x.length-y.length)[i];
  const used=new Set(chosen.flatMap(v=>f.edges[v]));
  const retained=new Set(f.blocking_triple.flatMap(v=>f.edges[v]));
  cells.forEach((cell,t)=>assert.equal(cell.className,
    used.has(t)?'taken':scope==='local'&&!retained.has(t)?'skip':'left'));
  assert.equal(get('choices').textContent.split(' · ')[1].split(', ').length,chosen.length);
  seen++;get('next').onclick();
 }
 assert.equal(get('number').textContent,'Matching 1 of '+n);
 get('back').onclick();
 assert.equal(get('number').textContent,'Matching '+n+' of '+n);
}
console.log('Verified',seen,'replay states, token identities, embedded data and reverse navigation')
