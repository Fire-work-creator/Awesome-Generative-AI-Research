'use strict';
const $ = id => document.getElementById(id);
const esc = s => String(s ?? '').replace(/[&<>"']/g, c => ({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
const icon = name => '<svg aria-hidden="true"><use href="#i-' + name + '"/></svg>';
const format = value => value.toLocaleString('en-US');
const size = 9;
const filters = ['year','venue','field','status','code','dataLink','fav'];
const modal = $('modal');
const detail = $('detail');
const storage = {
  get(key, fallback) {
    try { return JSON.parse(localStorage.getItem('atlas.' + key)) ?? fallback; }
    catch { return fallback; }
  },
  set(key, value) {
    try { localStorage.setItem('atlas.' + key, JSON.stringify(value)); return true; }
    catch { return false; }
  }
};
const favorites = new Set(storage.get('saved', []));
let state = {...defaults};
let entries = [];
let timer;
function notify(text) {
  clearTimeout(timer);
  (modal.open ? modal : document.body).append($('notice'));
  $('notice').textContent = text;
  timer = setTimeout(() => { $('notice').textContent = ''; }, 2000);
}
function theme(dark) {
  document.documentElement.classList.toggle('dark', dark);
  $('theme').innerHTML = icon(dark ? 'sun' : 'moon');
  $('theme').setAttribute('aria-label', dark ? '切换浅色模式' : '切换深色模式');
  document.querySelector('meta[name=theme-color]').content = dark ? '#101013' : '#ffffff';
}
theme(storage.get('dark', false));
$('theme').onclick = () => {
  theme(!document.documentElement.classList.contains('dark'));
  storage.set('dark', document.documentElement.classList.contains('dark'));
};
function menu(open) {
  $('menu').setAttribute('aria-expanded', String(open));
  $('nav').classList.toggle('open', open);
  $('menu').innerHTML = icon(open ? 'close' : 'menu');
}
$('menu').onclick = () => menu(!$('nav').classList.contains('open'));
function options(id, label, values) {
  $(id).add(new Option(label, ''));
  for (const value of values) $(id).add(new Option(value, value));
}
const distinct = fn => [...new Set(works.map(fn).filter(Boolean))].sort();
options('year', '全部年份', distinct(p => p.year).reverse());
options('venue', '会议与期刊', distinct(p => venues.get(p)));
options('field', '研究方向', Object.keys(themes));
options('status', '代码状态', distinct(p => p.codeStatus));
$('status').add(new Option('原表未填写', '__empty'));
kinds.forEach((kind, i) => {
  const type = typeKey[i];
  const b = document.createElement('button');
  b.textContent = kind;
  b.dataset.type = type;
  b.onclick = () => update({type, year:'', venue:'', status:'', code:false, dataLink:false,
    sort:i > 2 ? 'default' : 'recent'});
  $('tabs').append(b);
  if (!i) return;
  const n = document.createElement('button');
  n.innerHTML = '<strong>' + format(catalog.filter(p => p.kind === kind).length) +
    '</strong><span>' + ['','论文','会议活动','研究者','实验室与团队'][i] + icon('chevron') + '</span>';
  n.onclick = () => enter({type});
  $('numbers').append(n);
});

function panel(open) {
  $('panel').hidden = !open;
  $('filters').setAttribute('aria-expanded', String(open));
}
function saveButton(p, full = false) {
  const saved = favorites.has(p.id);
  const text = saved ? '取消收藏' : '收藏';
  return '<button class="' + (full ? 'full-save' : 'save') + '" data-save="' + esc(p.id) +
    '" aria-label="' + text + ' #' + esc(p.id) + '" title="' + text + '" aria-pressed="' + saved +
    '">' + icon('star') + (full ? (saved ? '已收藏' : '收藏') : '') + '</button>';
}
function card(p) {
  const source = [p.source,p.source?.includes(p.year) ? '' : p.year].filter(Boolean).join(' · ');
  const foot = [
    p.code ? icon('code') + '代码或项目' : '',
    p.access && p.kind !== '研究者' ? icon('data') + '数据' : '',
    p.focus ? '重点研究者' : ''
  ].filter(Boolean);
  return '<article class="card"><div class="meta"><span>' + esc(p.kind) + '</span><span>' + esc(source) +
    '</span>' + saveButton(p) + '</div><h3><button data-id="' + esc(p.id) + '">' + esc(p.title) +
    '</button></h3><p>' + esc(p.description || p.who || p.topic) + '</p><div class="card-foot"><span>#' +
    esc(p.id) + '</span>' + foot.map(v => '<span>' + v + '</span>').join('') + icon('next') + '</div></article>';
}
function paginate(pages) {
  const nav = $('pager');
  nav.replaceChildren();
  if (pages <= 1) return;
  function add(n, label, title) {
    const b = document.createElement('button');
    b.textContent = label;
    b.setAttribute('aria-label', title);
    if (n === state.page) b.setAttribute('aria-current', 'page');
    b.disabled = n < 1 || n > pages;
    b.onclick = () => { update({page:n}); $('library').scrollIntoView(); };
    nav.append(b);
  }
  add(state.page-1, '‹', '上一页');
  let prev = 0;
  for (let n = 1; n <= pages; n++) {
    if (n !== 1 && n !== pages && Math.abs(n-state.page) > 1) continue;
    if (n > prev + 1) nav.append('…');
    add(n, n, '第 ' + n + ' 页');
    prev = n;
  }
  add(state.page+1, '›', '下一页');
}
function render() {
  for (const tab of $('tabs').children) tab.setAttribute('aria-pressed', tab.dataset.type === state.type);
  for (const k of ['year','venue','status','dataFilter']) $(k).hidden = isPerson(state);
  $('flag').textContent = state.type === 'people' ? '重点研究者' : state.type === 'labs' ? '有团队链接' : '含代码或项目';
  for (const k of [...filters,'q','sort']) {
    const prop = typeof defaults[k] === 'boolean' ? 'checked' : 'value';
    if ($(k)[prop] !== state[k]) $(k)[prop] = state[k];
  }
  $('search').value = state.q;
  entries = matches(state, favorites);
  const pages = Math.ceil(entries.length / size);
  state.page = Math.min(state.page, Math.max(pages, 1));
  const active = filters.filter(key => state[key]).length;
  $('filters').querySelector('span').textContent = active || '';
  $('paired').setAttribute('aria-pressed', paired());
  $('count').textContent = (state.fav ? '已收藏 ' : '共 ') + format(entries.length) + ' 条记录';
  $('reset').hidden = !(active || state.q || state.type !== 'all');
  $('export').disabled = !entries.length;
  $('results').innerHTML = entries.slice((state.page-1)*size,state.page*size).map(card).join('') ||
    '<div class="empty"><h3>' + (state.fav && !favorites.size ? '还没有收藏' : '没有匹配的记录') +
    '</h3><p>' + (state.fav && !favorites.size ? '点击条目右上角的书签，就能把它保存在这里。' : '试试减少关键词，或清除当前筛选。') +
    '</p><button id="all">浏览全部资源 ' + icon('next') + '</button></div>';
  if ($('all')) $('all').onclick = () => enter();
  paginate(pages);
}
// Hash parameters work both on GitHub Pages and when opening index.html directly.
function libraryURL() {
  const params = new URLSearchParams();
  for (const [k,v] of Object.entries(defaults)) {
    if (state[k] !== v) params.set(k, state[k] === true ? '1' : state[k]);
  }
  return '#library' + (params.size ? '?' + params : '');
}
function update(patch, push = false) {
  state = {...state, page:1, ...patch};
  render();
  history[push ? 'pushState' : 'replaceState'](null, '', libraryURL());
}
function enter(patch = {}) {
  panel(filters.some(k => patch[k]));
  update({...defaults, ...patch}, true);
  $('library').scrollIntoView();
}
const paired = () => state.type === 'papers' && state.code && state.dataLink;
$('find').onsubmit = e => { e.preventDefault(); $('search').blur(); enter({q:$('search').value.trim()}); };
for (const b of $('hot').children) b.onclick = () => enter({q:b.textContent});
$('saved').onclick = () => enter({fav:true});
$('filters').onclick = () => panel($('panel').hidden);
$('paired').onclick = () => {
  const on = !paired();
  update({type:'papers', code:on, dataLink:on, status:''});
  panel(on);
};
$('reset').onclick = () => { panel(false); update(defaults); };
$('export').onclick = () => exportCsv(entries);
for (const k of [...filters,'q','sort']) {
  $(k).oninput = () => update({[k]:$(k).type === 'checkbox' ? $(k).checked : $(k).value});
}

function toggleSave(id) {
  if (favorites.has(id)) favorites.delete(id);
  else favorites.add(id);
  const persisted = storage.set('saved',[...favorites]);
  if (state.fav) {
    render();
    history.replaceState(null,'',libraryURL());
  }
  for (const b of document.querySelectorAll('[data-save]')) {
    if (b.dataset.save === id) b.outerHTML = saveButton(index.get(id), b.classList.contains('full-save'));
  }
  notify(persisted ? (favorites.has(id) ? '已加入我的收藏' : '已取消收藏') : '浏览器已禁用本地保存，仅在本页生效');
}
function related(ids) {
  return [...ids].map(id => index.get(String(id))).filter(Boolean).map(p =>
    '<button class="related" data-id="' + esc(p.id) + '"><small>#' + esc(p.id) + '</small>' +
    esc(p.title) + icon('chevron') + '</button>').join('');
}
function record(p) {
  const fields = [['来源 / 机构',p.source],['年份',p.year],['作者或团队',p.who],['角色',p.role],
    ['方向',p.topic],['数据集',p.dataset],['代码状态',p.codeStatus]];
  const resources = [['url',['研究者','团队'].includes(p.kind) ? '主页' : '原始来源'],
    ['code','代码或项目'],['access',p.kind === '研究者' ? '团队' : '数据']];
  const anchors = resources.map(([key,label]) => (p[key] || []).filter(url => /^https?:\/\//i.test(url))
    .map((url,i) => '<a target="_blank" rel="noopener noreferrer" href="' + esc(url) + '">' +
      label + (i ? ' '+(i+1) : '') + icon('out') + '</a>').join('')).join('');
  const refs = links.get(p.id);
  return '<span class="kind">' + esc(p.kind) + ' · #' + esc(p.id) + '</span><h2 id="dialogTitle">' +
    esc(p.title) + '</h2>' + (p.description ? '<p>' + esc(p.description) + '</p>' : '') +
    '<div class="record-tools">' + saveButton(p,true) + '<button id="copy">' + icon('link') +
    '复制链接</button></div><dl>' + fields.filter(([,v]) => v).map(([k,v]) =>
      '<dt>' + k + '</dt><dd>' + esc(v) + '</dd>').join('') + '</dl><div class="links">' + anchors +
    '</div>' + (refs.size ? '<h3>相关条目</h3>' + related(refs) : '');
}
function reading(i) {
  const [title,question,ids,description] = paths[i];
  return '<span class="kind">阅读路线 0' + (i+1) + '</span><h2 id="dialogTitle">' +
    title + '</h2><h3>' + question + '</h3><p>' + description + '</p>' + related(ids);
}
$('paths').innerHTML = paths.map(([title,question],i) =>
  '<button class="path" data-path="' + i + '"><img loading="lazy" alt="" src="assets/route-' + i +
  '.svg"><small>0' + (i+1) + '</small><strong>' + title + '</strong><span>' + question +
  '</span>' + icon('next') + '</button>').join('');
const compact = matchMedia('(max-width:640px)');
compact.addEventListener('change', () => {
  if ($('charts').firstElementChild.getAttribute('aria-pressed') === 'true') chart(0);
});
function chart(i) {
  const [title,name,note] = charts[i];
  const url = 'figures/' + name + '.svg?v=2';
  $('chart').classList.remove('zoom');
  $('chart').parentNode.scrollLeft = 0;
  $('download').href = $('expand').href = url;
  $('chart').src = name === 'routes' && compact.matches ? 'figures/routes-mobile.svg?v=2' : url;
  $('chart').alt = title + '。' + note;
  $('caption').textContent = note;
  [...$('charts').children].forEach((b,j) => b.setAttribute('aria-pressed', i === j));
}
charts.forEach(([title],i) => {
  const b = document.createElement('button');
  b.textContent = title;
  b.onclick = () => {
    chart(i);
    history.replaceState(null,'','#stats?chart=' + charts[i][1]);
  };
  $('charts').append(b);
});
chart(0);
$('chart').onclick = () => {
  if (compact.matches && !$('chart').src.includes('routes-mobile')) $('chart').classList.toggle('zoom');
};
function placeholder() {
  $('search').placeholder = innerWidth < 380 ? '搜索论文、作者或 #编号' : '搜索论文、研究者、数据集或 #编号';
}
placeholder();
window.addEventListener('resize', placeholder);

// Show both counts and corresponding filters for the original full-text statistics.
function breakdown(title, key, labels, limit) {
  const rows = labels.map(value => {
    const counts = ['papers','events'].map(type => matches({...defaults,type,[key]:value}, favorites).length);
    return {value,counts,total:counts[0]+counts[1]};
  });
  if (key !== 'year') rows.sort((a,b) => b.total - a.total);
  const block = document.createElement('section');
  const max = Math.max(1, ...rows.map(r => r.total));
  block.innerHTML = '<h3>' + title + '</h3>' + rows.slice(0,limit).map(({value,counts,total}) =>
    '<div class="frequency"><strong>' + esc(value) + '</strong>' +
    '<div class="meter" aria-hidden="true">' + counts.map(n => '<i style="width:' + n*100/max + '%"></i>').join('') + '</div>' +
    counts.map((n,i) => '<button data-filter="' + esc(value) + '" data-type="' +
      (i ? 'events' : 'papers') + '">' + (i ? '活动 ' : '文献 ') + n + '</button>').join('') +
    '<span>共 ' + total + '</span></div>').join('');
  block.onclick = e => {
    const b = e.target.closest('button');
    if (b) enter({[key]:b.dataset.filter, type:b.dataset.type || 'all'});
  };
  $('tables').append(block);
}
$('breakdown').ontoggle = () => {
  if (!$('breakdown').open || $('tables').childElementCount) return;
  breakdown('研究方向','field',Object.keys(themes));
  breakdown('来源','venue',distinct(p => venues.get(p)),8);
  breakdown('年份','year',distinct(p => p.year).reverse());
};

let stack = [];
function openPage(key, push = true) {
  if (!modal.open) stack = [];
  if (push) stack.push(key);
  detail.innerHTML = typeof key === 'number' ? reading(key) : record(index.get(key));
  $('back').hidden = stack.length < 2;
  if (!modal.open) modal.showModal();
  $('close').focus({preventScroll:true});
  modal.scrollTop = 0;
  if ($('copy')) $('copy').onclick = async () => {
    const base = location.protocol === 'file:' ? 'https://fire-work-creator.github.io/Awesome-Generative-AI-Research/' : location.href.split('#')[0];
    const url = base + '#record/' + encodeURIComponent(key);
    try { await navigator.clipboard.writeText(url); notify('链接已复制'); }
    catch { window.prompt('复制条目链接', url); }
  };
}
$('back').onclick = () => { stack.pop(); openPage(stack.at(-1),false); };
$('close').onclick = () => modal.close();
modal.onclose = () => {
  $('notice').textContent = '';
  document.body.append($('notice'));
  if (location.hash.startsWith('#record/')) history.replaceState(null, '', '#library');
};
document.addEventListener('click', e => {
  if (!e.composedPath().includes($('menu')) && $('nav').classList.contains('open')) menu(false);
  const b = e.target.closest('[data-id],[data-path],[data-save]');
  if (b?.dataset.id) openPage(b.dataset.id);
  else if (b?.dataset.path) openPage(Number(b.dataset.path));
  else if (b?.dataset.save) toggleSave(b.dataset.save);
  if (e.target === modal) {
    const r = modal.getBoundingClientRect();
    if (e.clientX < r.left || e.clientX > r.right || e.clientY < r.top || e.clientY > r.bottom) modal.close();
  }
});
document.addEventListener('keydown', e => {
  if (e.key === 'Escape') menu(false);
  if (e.key === '/' && !modal.open && !e.metaKey && !e.ctrlKey && !e.altKey && !e.target.matches('input,select')) {
    e.preventDefault();
    $('library').scrollIntoView();
    $('q').focus({preventScroll:true});
  }
});
function route() {
  const [key,query] = location.hash.slice(1).split('?');
  if (modal.open) modal.close();
  if (key === 'record' || key.startsWith('record/')) {
    const id = key.slice(7);
    $('library').scrollIntoView();
    if (index.has(id)) openPage(id);
    else notify('没有找到该编号');
  } else if (key === 'library') {
    const params = new URLSearchParams(query);
    state = {...defaults};
    for (const [k,v] of Object.entries(defaults)) {
      if (!params.has(k)) continue;
      const val = params.get(k);
      if (k === 'type' && !typeKey.includes(val)) continue;
      if ($(k)?.tagName === 'SELECT' && ![...$(k).options].some(o => o.value === val)) continue;
      state[k] = typeof v === 'boolean' ? val === '1' : k === 'page' ? Math.max(1,parseInt(val,10)||1) : val;
    }
    if (isPerson(state)) Object.assign(state,{year:'',venue:'',status:'',dataLink:false});
    panel(filters.some(k => state[k]));
    render();
    $('library').scrollIntoView();
  } else if (key === 'stats') {
    const wanted = new URLSearchParams(query).get('chart');
    chart(Math.max(0, charts.findIndex(c => c[1] === wanted)));
    $('stats').scrollIntoView();
  } else if (['routes','top'].includes(key)) $(key).scrollIntoView();
}
window.addEventListener('hashchange', route);
render();
route();
