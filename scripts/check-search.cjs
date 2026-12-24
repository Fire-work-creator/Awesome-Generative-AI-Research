// Exercise the same data and query code as the static site, without a browser or npm.
const assert = require('node:assert/strict');
const { readFileSync, existsSync } = require('node:fs');
const { join } = require('node:path');
const vm = require('node:vm');
const docs = join(__dirname, '..', 'docs');
const src = ['catalog.js','model.js'].map(file => readFileSync(join(docs,file),'utf8')).join('\n');
const { catalog, defaults, links, matches, paths, charts } = vm.runInNewContext(
  src + '\n({ catalog, defaults, links, matches, paths, charts })', {}, { timeout: 5000 });
const search = (patch, favorites = new Set()) => matches({...defaults,...patch},favorites);
assert.equal(search({}).length,catalog.length);
assert.equal(search({q:'#79'})[0].id,'79');
assert.equal(search({q:'diffm4ri BRATS',type:'papers'})[0].id,'79');
assert.equal(search({fav:true},new Set(['79'])).length,1);
assert.equal(search({q:'#unknown'}).length,0);
assert.equal(search({type:'papers',code:true,dataLink:true}).length,
  catalog.filter(p=>p.kind==='文献' && p.code && p.access).length);
for (const [id,neighbors] of links) {
  for (const other of neighbors) assert(links.get(other).has(id), id);
}
paths.forEach(([, ,ids],i) => {
  assert(existsSync(join(docs,'assets','route-'+i+'.svg')));
  for (const id of ids) assert(links.has(String(id)),id);
});
for (const [,name] of charts) assert(existsSync(join(docs,'figures',name+'.svg')));
console.log('Search, bookmarks, references and reading paths OK');
