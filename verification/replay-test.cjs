const assert=require("assert/strict");
const str=require("fs").readFileSync('index.html','utf8').split('<script>')[1].split('</script>')[0];
function make(){return {children:[],attrs:{},style:{},append(el){this.children.push(el)},setAttribute(k,v){this.attrs[k]=v},replaceChildren(){this.children=[]}}}
let dict={}; const get=x=>dict[x]??=make();
const document={getElementById:get,createElement:make};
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
  seen++;get('next').onclick();
 }
 assert.equal(get('number').textContent,'Matching 1 of '+n);
 get('back').onclick();
 assert.equal(get('number').textContent,'Matching '+n+' of '+n);
}
console.log('Verified',seen,'replay states and reverse navigation')
