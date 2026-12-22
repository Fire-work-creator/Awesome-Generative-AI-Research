const $ = id => document.getElementById(id);
const [tabs,q,year,venue,field,code,sort,results,modal,detail] =
  'tabs q year venue field code sort results modal detail'.split(' ').map($);
const index = new Map(catalog.map(p=>[p.id,p]));
const kinds = ['全部','文献','会议活动','研究者','团队'];
const themes = {
  '医学影像':/医学|临床|medical|clinical|MRI|radiolog|CT\b|chest|X-ray|pathology|ultrasound|healthcare/i,
  '扩散模型':/diffusion|扩散|DDPM|DDIM/i,
  '流匹配':/flow matching|流匹配|rectified flow/i,
  '三维生成':/3D|三维|volumetric/i,
  '视频与时序':/视频|video|longitudinal|temporal|纵向/i,
  '多模态':/多模态|跨模态|multi.modal|multimodal|cross.modal|vision.language/i,
  '报告生成':/报告生成|report generation|radiology report/i
};
const paths=[
 ['缺失序列与脑 MRI','先比较回归与生成式补全，再看多中心差异是否影响病灶边界。',[604,403,79,446,445]],
 ['纵向放射学报告','从评价基准到历史证据，区分新增、消退和稳定三类描述。',[75,83,899,900,920]],
 ['从扩散到流匹配','先读采样与速度场，再比较少步方法的误差与实际耗时。',[409,410,413,624,803,901]],
 ['可控图像与视频','关注条件控制、跨帧记忆和多镜头一致性。',[245,246,921,915,922]]
];
const esc = s=>String(s??'').replace(/[&<>"']/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
const text = p=>[p.title,p.source,p.topic,p.who,p.description,p.dataset,p.role,p.codeStatus,p.year].filter(Boolean).join(' ');
const search = new Map(catalog.map(p=>[p,text(p).toLowerCase()]));
const group=p=>p.source?.match(/\b(?:AAAI|ICLR|CVPR|ICCV|ECCV|MICCAI|ISBI|NeurIPS|IJCAI|ACM MM|ICML|SIGGRAPH|ACL|IEEE TPAMI|IEEE TMI|IEEE JBHI)\b/i)?.[0].toUpperCase() || p.source?.replace(/\s*20\d\d.*$/,'').slice(0,55);
function options(el,label,values){
  el.innerHTML='<option value="">'+label+'</option>'+values.map(v=>'<option>'+esc(v)+'</option>').join('');
}
const works=catalog.filter(p=>kinds.slice(1,3).includes(p.kind));
options(year,'全部年份',[...new Set(works.map(p=>p.year).filter(Boolean))].sort().reverse());
options(venue,'全部会议与期刊',[...new Set(works.map(group).filter(Boolean))].sort());
options(field,'全部方向',Object.keys(themes));
const statusFilter=$('status'), dataLink=$('dataLink');
options(statusFilter,'全部代码状态',[...new Set(works.map(p=>p.codeStatus).filter(Boolean))].sort());
statusFilter.add(new Option('原表未填写','__empty'));
let kind='全部', page=0;
const size=12;
function select(k){
  kind=k; year.value=venue.value='';code.checked=false;
  const person=k==='研究者'||k==='团队';
  statusFilter.value=""; dataLink.checked=false;
  statusFilter.hidden=$('dataFilter').hidden=year.hidden=venue.hidden=person;
  $('flag').textContent=k==='研究者'?'重点研究者':k==='团队'?'有团队链接':'含代码或项目';
  sort.selectedIndex=person?1:0;
  render();
}
for(const k of kinds){
  const b=document.createElement('button');
  b.innerHTML=k+'<em>'+catalog.filter(p=>k==='全部'||p.kind===k).length.toLocaleString('en-US')+'</em>';
  b.onclick=()=>select(k);tabs.append(b);
}
function reset(term=''){q.value=term;field.value='';select('全部')}
$('reset').onclick=()=>reset();
for(const v of ['MRI','Flow Matching','MICCAI','AAAI 2027']){
  const b=document.createElement('button');b.textContent=v;b.onclick=()=>reset(v);$('hot').append(b);
}
function render(next=0){
  page=next;
  [...tabs.children].forEach((el,i)=>el.classList.toggle('active',kinds[i]===kind));
  const words=q.value.trim().toLowerCase().split(/\s+/);
  const list=catalog.filter(p=>
    (kind==='全部'||p.kind===kind)&&(!year.value||p.year===year.value)&&
    (!venue.value||(works.includes(p)&&group(p)===venue.value))&&
    (!field.value||themes[field.value].test(search.get(p)))&&
    (!dataLink.checked||(p.access?.length && works.includes(p)))&&
    (!statusFilter.value||(p.codeStatus||'__empty')===statusFilter.value && works.includes(p))&&
    (!code.checked||(kind==='研究者'?p.focus:kind==='团队'?p.url:p.code))&&
    words.every(w=>w.startsWith('#')?p.id.toLowerCase()===w.slice(1):search.get(p).includes(w)||p.id.toLowerCase()===w));
  if(sort.selectedIndex===0)list.sort((a,b)=>(b.year||0)-(a.year||0));
  if(sort.selectedIndex===2)list.sort((a,b)=>a.title.localeCompare(b.title,'zh'));
  $('export').disabled=!list.length;
  $('export').onclick=()=>exportCsv(list);
  $('count').textContent='找到 '+list.length.toLocaleString('en-US')+' 条记录';
  results.innerHTML=list.slice(page*size,(page+1)*size).map(p=>
    '<button class="card" data-id="'+esc(p.id)+'"><span class="meta"><span class="tag">'+p.kind+
    '</span><span>'+esc([p.source,p.source?.includes(p.year)?'':p.year].filter(Boolean).join(' · '))+
    '</span><span class="id">#'+esc(p.id)+'</span></span><strong>'+esc(p.title)+
    '</strong><span class="sub">'+esc(p.description||p.who||p.topic||'暂无摘要')+
    '</span><span class="bottom"><span>'+esc(p.code?'〈/〉 代码或项目':p.focus?'重点研究者':(p.topic||p.role||'查看详情').slice(0,26))+
    '</span><span>↗</span></span></button>').join('')||'<p>没有匹配的记录。可以减少关键词或重置筛选。</p>';
  const pages=Math.ceil(list.length/size);
  $('pager').innerHTML=pages>1?'<button id="prev">上一页</button>'+(page+1)+' / '+pages+'<button id="next">下一页</button>':'';
  if(pages>1)for(const [id,offset] of [['prev',-1],['next',1]]){
    $(id).disabled=page+offset<0||page+offset>=pages;
    $(id).onclick=()=>{render(page+offset);$('library').scrollIntoView()};
  }
}
for(const el of [q,year,venue,field,code,sort,statusFilter,dataLink])el.oninput=()=>render();
function exportCsv(list){
  const columns={id:'编号',kind:'类型',title:'名称',year:'年份',source:'来源或机构',who:'作者或团队',
    topic:'方向',dataset:'数据集',codeStatus:'代码状态（原表）',url:'来源链接',code:'代码或项目链接',access:'数据或团队链接'};
  function cell(value){
    let s=Array.isArray(value)?value.join(' | '):String(value??'');
    if(/^\s*[=+@-]/.test(s))s="'"+s;
    return '"'+s.replaceAll('"','""')+'"';
  }
  const rows=[Object.values(columns),...list.map(p=>Object.keys(columns).map(k=>p[k]))];
  const csv=rows.map(row=>row.map(cell).join(',')).join('\r\n');
  const a=document.createElement('a');
  a.href=URL.createObjectURL(new Blob(['\uFEFF',csv],{type:'text/csv;charset=utf-8'}));
  a.download='GenAI-Atlas-'+list.length+'.csv';
  a.click();
  setTimeout(()=>URL.revokeObjectURL(a.href),10000);
}
function show(body){
  detail.innerHTML=body;
  if(!modal.open)modal.showModal();
  modal.scrollTop=0;
}
function related(ids){
  return ids.map(id=>index.get(String(id))).filter(Boolean).map(p=>
    '<button class="route" data-id="'+esc(p.id)+'"><small>#'+esc(p.id)+'</small>　'+esc(p.title)+'</button>').join('');
}
function openRecord(p){
  const fields=[['来源 / 机构',p.source],['年份',p.year],['内容',p.description],['作者、报告人或团队',p.who],['角色',p.role],['方向',p.topic],['数据',p.dataset],['代码状态（原表）',p.codeStatus]];
  const links=[['url',p.kind==='研究者'||p.kind==='团队'?'主页':'原始来源'],['code','代码或项目'],['access',p.kind==='研究者'?'团队':'数据']];
  show('<small>'+p.kind+'　#'+esc(p.id)+'</small><h2>'+esc(p.title)+'</h2><dl>'+
    fields.filter(([,v])=>v).map(([k,v])=>'<dt>'+k+'</dt><dd>'+esc(v)+'</dd>').join('')+'</dl><div class="links">'+
    links.map(([key,label])=>(p[key]||[]).map((url,i)=>'<a target="_blank" rel="noopener noreferrer" href="'+esc(url)+'">'+label+(i?' '+(i+1):'')+' ↗</a>').join('')).join('')+
    '</div>'+(p.refs?.length?'<h3>相关条目</h3>'+related(p.refs):''));
}
document.addEventListener('click',e=>{
  const b=e.target.closest('[data-id]');if(b)openRecord(index.get(b.dataset.id));
  if(e.target===modal)modal.close();
});
$('routes').onclick=()=>show('<h2>四条阅读路线</h2>'+paths.map(([title,hint,ids])=>'<h3>'+title+'</h3><p>'+hint+'</p>'+related(ids)).join(''));
$('stats').onclick=()=>{
  function chart(title,labels,fn){
    const values=labels.map(l=>[l,works.filter(p=>fn(p,l)).length]).sort((a,b)=>b[1]-a[1]);
    return '<h3>'+title+'</h3>'+values.slice(0,8).map(([l,n])=>'<div>'+esc(l)+'　'+n+'<progress value="'+n+'" max="'+values[0][1]+'"></progress></div>').join('');
  }
  show('<h2>文献与活动分布</h2><p>共 '+works.length+' 条。年份取原表时间或来源中的首个年份，方向按关键词匹配，可重叠。</p>'+
    chart('研究方向',Object.keys(themes),(p,l)=>themes[l].test(search.get(p)))+
    chart('来源前八位',[...new Set(works.map(group).filter(Boolean))],(p,l)=>group(p)===l)+
    chart('年份分布',[...new Set(works.map(p=>p.year).filter(Boolean))],(p,l)=>p.year===l));
};
$('theme').onclick=()=>document.documentElement.classList.toggle('dark');
document.onkeydown=e=>{if(e.key==='/'&&!modal.open&&document.activeElement!==q){e.preventDefault();q.focus()}};
render();
