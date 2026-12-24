// The survey remains read-only. All search and reverse-link indexes are local.
const kinds = ['全部', '文献', '会议活动', '研究者', '团队'];
const typeKey = ['all', 'papers', 'events', 'people', 'labs'];
const themes = {
  '医学影像': /医学|临床|medical|clinical|MRI|radiolog|\bCT\b|chest|X-ray|pathology|ultrasound|healthcare/i,
  '扩散模型': /diffusion|扩散|DDPM|DDIM/i,
  '流匹配': /flow matching|流匹配|rectified flow/i,
  '三维生成': /3D|三维|volumetric/i,
  '视频与时序': /视频|video|longitudinal|temporal|纵向/i,
  '多模态': /多模态|跨模态|multi.modal|multimodal|cross.modal|vision.language/i,
  '报告生成': /报告生成|report generation|radiology report/i
};
const paths = [
  ['脑 MRI 序列补全', '合成缺失序列后，小病灶的边界还清晰吗？', [604,403,79,446,445], '从多中心影像差异读起。固定序列、患者划分和分割器，比较回归与生成式补全。最后区分普通序列补全与增强图像合成。'],
  ['纵向放射学报告', '怎样区分真实的病情变化和对历史报告的照抄？', [75,83,899,900,920], '先看评价基准和图文对齐，再比较 STRIVE 与 RACE 的配对方式。把新增、消退和稳定分开评估。'],
  ['扩散与流匹配', '减少采样步数，哪些局部细节最先丢失？', [409,410,413,624,803,901], '从 DDIM、得分模型和速度场出发，比较推理轨迹。在同一设备和输入尺寸下记录网络调用次数、耗时和重建误差。'],
  ['可控图像与视频', '镜头切换时，怎样保留主体身份和自然运动？', [245,246,921,915,922], '从条件控制和 Transformer 架构读起，对照 FadeMem 与 MoviEdit。分别检查背景漂移、主体运动和遮挡恢复。']
];
const charts = [
  ['阅读路线','routes','沿箭头阅读每组论文。搜索图中的编号，可打开对应记录。'],
  ['团队关联','network','从 NeurIPS 2025 的 SPIGM 研讨会出发，沿连线找到相关研究者、研究团队和其他会议活动。'],
  ['实验设计','experiment','三组使用同一个模型，依次加入历史胸片与既往报告。底部列出各组的评价重点，实验尚未运行。'],
  ['年份分布','years','按调研记录中的年份统计文献和会议活动。2027 年为定向收录，数量仅代表本库覆盖范围。'],
  ['研究方向','topics','在论文题名、中文要点和主题中匹配关键词，一篇论文可属于多个方向。圆点表示有代码或项目链接的文献，菱形表示该方向的全部文献。'],
  ['会议对比','venues','按来源中的会议简称合并各届记录。只列出十个会议系列，期刊与预印本不计入。'],
  ['资源覆盖','resources','按文献是否附有代码或项目链接、数据链接分组。项目页可能尚未发布代码，部分数据需申请。']
];
const index = new Map(catalog.map(p => [p.id, p]));
const links = new Map(catalog.map(p => [p.id, new Set(p.refs || [])]));
const works = catalog.filter(p => ['文献','会议活动'].includes(p.kind));
const phrases = new Map();
const venues = new Map();
for (const p of catalog) {
  // Only use explicit survey associations. A name alone cannot establish identity.
  for (const id of p.refs || []) links.get(id)?.add(p.id);
  const fields = [p.title,p.source,p.topic,p.who,p.description,p.dataset,p.role,p.codeStatus,p.year];
  phrases.set(p, fields.filter(Boolean).join(' ').normalize('NFKC').toLowerCase());
  const series = p.source?.match(/\b(?:AAAI|ICLR|CVPR|ICCV|ECCV|MICCAI|ISBI|NeurIPS|IJCAI|ACM MM|ICML|SIGGRAPH|ACL|IEEE TPAMI|IEEE TMI|IEEE JBHI)\b/i);
  venues.set(p, series?.[0].toUpperCase() || p.source?.replace(/\s*20\d\d.*$/, '').slice(0,55));
}
const defaults = {type:'all', q:'', year:'', venue:'', field:'', status:'', code:false, dataLink:false, fav:false, sort:'recent', page:1};
const isPerson = s => ['people','labs'].includes(s.type);
function matches(s, stars) {
  const kind = kinds[typeKey.indexOf(s.type)];
  const words = s.q.normalize('NFKC').trim().toLowerCase().split(/\s+/);
  const list = catalog.filter(p => {
    if (s.type !== 'all' && p.kind !== kind) return false;
    if (s.fav && !stars.has(p.id)) return false;
    const work = p.kind === '文献' || p.kind === '会议活动';
    if (s.year && p.year !== s.year) return false;
    if (s.venue && (!work || venues.get(p) !== s.venue)) return false;
    if (s.field && !themes[s.field].test(phrases.get(p))) return false;
    if (s.status && (!work || (p.codeStatus || '__empty') !== s.status)) return false;
    if (s.dataLink && (!work || !p.access?.length)) return false;
    if (s.code && !(s.type === 'people' ? p.focus : s.type === 'labs' ? p.url?.length : p.code?.length)) return false;
    return words.every(w => w.startsWith('#') ? p.id.toLowerCase() === w.slice(1) :
      phrases.get(p).includes(w) || p.id.toLowerCase() === w);
  });
  if (s.sort === 'recent') list.sort((a,b) => (b.year||0) - (a.year||0));
  if (s.sort === 'name') list.sort((a,b) => a.title.localeCompare(b.title, 'zh'));
  return list;
}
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
