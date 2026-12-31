// A Streamlit v2 component. Python supplies one rendered document at a time;
// the independent scroll positions, chapter jumps and highlights stay local.
const paths = {
  search: "M16 16l5 5M18 10.5A7.5 7.5 0 1 1 3 10.5a7.5 7.5 0 1 1 15 0Z",
  calendar: "M5 5h14a2 2 0 0 1 2 2v12a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2V7a2 2 0 0 1 2-2ZM7 3v4m10-4v4M3 10h18",
  left: "m15 6-6 6 6 6", right: "m9 6 6 6-6 6", up: "m6 15 6-6 6 6", down: "m6 9 6 6 6-6",
  x: "M6 6l12 12M6 18 18 6", top: "M5 4h14M12 21V9m-5 5 5-5 5 5",
  external: "M14 4h6v6m0-6L10 14M10 5H5a1 1 0 0 0-1 1v13a1 1 0 0 0 1 1h13a1 1 0 0 0 1-1v-5",
  download: "M12 3v12m-5-5 5 5 5-5M4 16v3a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2v-3",
  panel:"M5 4h14a2 2 0 0 1 2 2v12a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2V6a2 2 0 0 1 2-2ZM9 4v16",
  moon:"M20.5 14A9 9 0 0 1 10 3.5 9 9 0 1 0 20.5 14Z",
  sun:"M17 12a5 5 0 1 1-10 0 5 5 0 1 1 10 0M12 2v2m0 16v2M2 12h2m16 0h2M5 5l1.5 1.5m11 11L19 19M19 5l-1.5 1.5m-11 11L5 19",
  list:"M4 6h1m4 0h11M4 12h1m4 0h11M4 18h1m4 0h11",
};
function icon(name) {
  return '<svg viewBox="0 0 24 24" width="18" height="18" fill="none" aria-hidden="true" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round"><path d="'+paths[name]+'"/></svg>';
}
function node(tag, cls, text) {
  const n = document.createElement(tag);
  if (cls) n.className = cls;
  if (text) n.textContent = text;
  return n;
}
function button(label, fn, active) {
  const b = node("button", "", label);
  b.type = "button";
  b.onclick = fn;
  if (active !== undefined) b.setAttribute("aria-pressed", String(active));
  return b;
}
function pref(key, value) {
  try {
    if (value === undefined) return localStorage.getItem("radar."+key);
    localStorage.setItem("radar."+key, value);
  } catch { /* Reading also works with local storage disabled. */ }
}
function highlight(container, query) {
  const hits = [];
  if (!query) return hits;
  const walker = document.createTreeWalker(container, NodeFilter.SHOW_TEXT);
  const needle = query.toLowerCase();
  const texts = [];
  while (walker.nextNode()) texts.push(walker.currentNode);
  for (const t of texts) {
    const body = t.data.toLowerCase();
    let at = body.indexOf(needle), end = 0;
    if (at < 0) continue;
    const fragment = document.createDocumentFragment();
    while (at >= 0) {
      const mark = node("mark", "", t.data.slice(at, at+needle.length));
      fragment.append(t.data.slice(end, at), mark);
      hits.push(mark);
      end = at + needle.length;
      at = body.indexOf(needle, end);
    }
    fragment.append(t.data.slice(end));
    t.replaceWith(fragment);
  }
  return hits;
}
function addAttachments(box, article, filename) {
  box.replaceChildren();
  if (article.csv) {
    const head = node("h2", "", "候选名单 · "+article.stocks.length+" 只");
    const csv = node("a","file-link","下载 CSV");
    csv.href = "data:text/csv;base64,"+article.csv;
    csv.download = filename+".csv";
    box.append(head, csv);
    if (article.stocks.length) {
      const table = node("table");
      const columns = ["wind_code","基线简称","形态","行业","收盘","EMA9","EMA21","突破日"];
      const row = table.createTHead().insertRow();
      for (const key of columns) row.append(node("th", "", key==="wind_code" ? "代码" : key));
      const body = table.createTBody();
      for (const stock of article.stocks) {
        const tr = body.insertRow();
        for (const key of columns) tr.insertCell().textContent = stock[key] || "—";
      }
      box.append(table);
    }
  }
  if (article.chart) {
    const img = node("img");
    img.src = "data:image/svg+xml;base64," + article.chart;
    img.alt = "本期候选股日线与均线对照图";
    const download = node("a","file-link","下载 SVG");
    download.download = filename+".svg";
    download.href = img.src;
    const zoom = button("",()=>zoom.classList.toggle("zoomed"));
    zoom.className = "chart";
    zoom.title = "点击切换原始尺寸";
    zoom.append(img);
    box.append(node("h2", "", "K 线对照"), download, zoom);
  }
}

export default function({parentElement, data, setStateValue}) {
  const root = parentElement.querySelector(".desk");
  const $ = s=>root.querySelector(s);
  const $$ = s=>Array.from(root.querySelectorAll(s));
  const {current:c, article, query:q, items, results} = data;
  const pane = $(".reading"), sidebar = $(".issues"), input = $(".search input");
  const mobile = ()=>root.clientWidth < 800;
  const drawer = show=>{
    root.classList.toggle("open", show);
    $(".veil").hidden = !show;
  };
  const move = (id, query="", keepOpen=false)=>{
    if (!id) return;
    if (!keepOpen) drawer(false);
    if (id===c.id && query===q) return;
    setStateValue("view", {id,q:query});
  };
  const initial = data.first_visit && !root.dataset.started;
  root.dataset.started = "1";
  if (initial) {
    const last = pref("channel");
    const id = data.libraries.find(x=>x.latest[last])?.latest[last];
    if (id && id !== c.id) move(id);
  }
  pref("channel",c.tag);
  $$("[data-icon]").forEach(n=>n.innerHTML=icon(n.dataset.icon));
  const theme = $(".theme");
  function appearance(value) {
    root.dataset.theme=value;
    theme.innerHTML=icon(value==="dark"?"sun":"moon");
    theme.title=value==="dark"?"切换到浅色":"切换到深色";
  }
  appearance(pref("theme") || (window.matchMedia("(prefers-color-scheme: dark)").matches?"dark":"light"));
  theme.onclick=()=>{
    appearance(root.dataset.theme==="dark"?"light":"dark");
    pref("theme",root.dataset.theme);
  };
  const sizePanel=$(".size-menu");
  let size=Number(pref("size"))||16;
  function resize(step) {
    size=Math.max(14,Math.min(22,size+step));
    root.style.setProperty("--font",size+"px");
    $(".size-menu span").textContent=size+" px";
    $(".size-menu button:first-child").disabled=size===14;
    $(".size-menu button:last-child").disabled=size===22;
    pref("size",String(size));
  }
  resize(0);
  const menu=show=>{
    sizePanel.hidden=!show;
    $(".text-size").setAttribute("aria-expanded",String(show));
  };
  $(".text-size").onclick=()=>menu(sizePanel.hidden);
  $(".size-menu button:first-child").onclick=()=>resize(-1);
  $(".size-menu button:last-child").onclick=()=>resize(1);
  root.onpointerdown=e=>{if(!e.target.closest(".font-settings")) menu(false)};
  $(".drawer").onclick=()=>{
    if (mobile()) drawer(!root.classList.contains("open"));
    else root.classList.toggle("fold");
  };
  $(".close-history").onclick=$(".veil").onclick=()=>drawer(false);

  // Keep the last visited issue in each library while switching between them.
  const memory=root._library || (root._library={});
  memory[data.group]=c.id;
  $(".libraries").replaceChildren(...data.libraries.map(lib=>
    button(lib.name,()=>move(memory[lib.name] || Object.values(lib.latest)[0]),lib.name===data.group)
  ));
  $(".channels").replaceChildren(...data.channels.map(v=>{
    const b=button(v.label,()=>move(v.id),v.active);
    if(v.fallback) {
      b.append(node("small","","最新"));
      b.title="本期没有该栏目，打开最新一期";
    }
    return b;
  }));
  function turn(key) {
    const id=data[key], issue=items.find(r=>r.id===id);
    $$("."+key).forEach(b=>{
      b.disabled=!id;
      b.onclick=()=>move(id);
      if (issue) b.title=issue.stamp.slice(5,16)+" · "+issue.title;
    });
  }
  turn("older");
  turn("newer");

  const month=$(".month");
  const months=[...new Set(items.map(r=>r.stamp.slice(0,7)))];
  month.replaceChildren(...months.map(m=>new Option(m.replace("-"," 年 ")+" 月",m)));
  month.value=c.stamp.slice(0,7);
  month.disabled=months.length<2;
  $(".latest").onclick=()=>move(data.latest);
  $(".latest").disabled=data.latest===c.id;
  $(".list-name strong").textContent=q?"搜索结果":"往期目录";
  $(".count").textContent=(q?results.length:items.length)+" 篇";
  $(".list-filters").hidden=!!q;
  $(".exit-search").hidden=!q;
  $(".archive-note").textContent=data.skipped?data.skipped+" 份文件暂不可读":
    q?"全部栏目 · 标题匹配优先":data.group==="主报告"?"按归档批次排列 · 北京时间":
      data.group==="独立雷达"?"按研究截点排列 · 北京时间":"按报告日期排列";
  function renderList() {
    const matches=q?results:items.filter(v=>v.stamp.startsWith(month.value));
    const oldScroll=sidebar.scrollTop;
    const keepScroll=sidebar.dataset.list===(q||c.tag+month.value);
    sidebar.dataset.list=q||c.tag+month.value;
    const list=document.createDocumentFragment();
    for(const r of matches) {
      const b=button("",()=>move(r.id,q));
      b.className="issue";
      b.setAttribute("aria-current",String(r.id===c.id));
      const meta=node("span","issue-time");
      meta.append(node("time","",r.stamp.slice(5,16).replace("-","/")));
      if(q) meta.append(node("em","",r.label));
      else if(r.id===data.latest) meta.append(node("em","","最新"));
      if(r.copies>1) meta.append(node("small","",r.copies+" 批同文"));
      const title=node("span","issue-title",r.title);
      b.append(meta,title);
      b.title=r.title;
      if(q) {
        const excerpt=node("span","snippet",r.snippet);
        highlight(title,q);
        highlight(excerpt,q);
        b.append(excerpt);
      }
      list.append(b);
    }
    if(!matches.length) list.append(node("p","empty","没有匹配的报告，请换个关键词试试。"));
    sidebar.replaceChildren(list);
    sidebar.scrollTop=keepScroll?oldScroll:0;
    const active=sidebar.querySelector('[aria-current="true"]');
    if(active) {
      const top=active.offsetTop, bottom=top+active.offsetHeight;
      if(top<sidebar.scrollTop || bottom>sidebar.scrollTop+sidebar.clientHeight)
        sidebar.scrollTop=Math.max(0,top-sidebar.clientHeight/3);
    }
  }
  month.onchange=()=>{
    const first=items.find(r=>r.stamp.startsWith(month.value));
    if(first) move(first.id,"",true);
  };
  renderList();

  input.placeholder="搜索全部 "+data.total+" 篇报告";
  input.value=q;
  const kbd=$("kbd");
  kbd.textContent=/Mac|iPhone|iPad/.test(navigator.platform)?"⌘ K":"Ctrl K";
  function showClear() {
    $(".clear").hidden=!input.value;
    kbd.hidden=!!input.value;
  }
  showClear();
  const exit=()=>{
    input.value="";showClear();
    move(c.id);
  };
  input.oninput=()=>{showClear();if(!input.value&&q)exit()};
  $(".search").onsubmit=e=>{
    e.preventDefault();
    const term=input.value.trim();
    if(!term){exit();return}
    input.blur();
    root.classList.remove("fold");
    if(mobile()) drawer(true);
    move(c.id,term,true);
  };
  $(".clear").onclick=$(".exit-search").onclick=$(".end-match").onclick=exit;
  if(q && mobile() && root.dataset.query!==q) drawer(true);
  root.dataset.query=q;

  // Only the Markdown parser's escaped output enters the document as HTML.
  const date=c.stamp.slice(0,10).split("-");
  $(".date").textContent=date[0]+" 年 "+date[1]+" 月 "+date[2]+" 日　·　"+c.label;
  $("h1").textContent=c.title;
  $(".source").href=article.url;
  $(".download").href="data:text/markdown;base64,"+article.download;
  $(".download").download=c.id+".md";
  const meta=[];
  if(c.cutoff) meta.push("信息截点 "+(c.cutoff.slice(0,10)===c.stamp.slice(0,10)?c.cutoff.slice(11):c.cutoff));
  if(c.trade) meta.push("交易日 "+c.trade);
  if(data.group==="主报告") meta.push("批次 "+c.stamp.slice(11,16));
  if(meta.length) meta.push("北京时间");
  $(".meta").replaceChildren(...meta.map(s=>node("span","",s)));
  $(".versions").replaceChildren();
  if(c.versions.length>1) {
    $(".versions").append("相同正文的批次", ...c.versions.map(v=>
      button(v.stamp.slice(5,16),()=>move(v.id,q),v.id===c.id)));
  }
  const notes=$(".provenance");
  notes.hidden=!article.details;
  notes.open=false;
  $(".provenance .prose").innerHTML=article.details;
  $(".content").innerHTML=article.html;
  addAttachments($(".attachments"),article,c.id);
  $$("article table").forEach(t=>{
    const wrap=node("div","table-wrap");
    t.replaceWith(wrap);
    wrap.append(t);
    if(t.rows[0]?.cells.length>6)wrap.classList.add("wide");
  });
  const jump=$(".jump");
  const heads=$$(".content h2, .content h3, .attachments h2");
  const sections=heads.filter(h=>h.tagName==="H2");
  const outline=sections.length>1 ? sections : heads;
  const go=(target,offset=14)=>{
    const bar=$(".compact").offsetHeight;
    pane.scrollTop+=target.getBoundingClientRect().top-pane.getBoundingClientRect().top-bar-offset;
  };
  const top=()=>{pane.scrollTop=0};
  $$(".go-top").forEach(b=>b.onclick=top);
  const labels=outline.map(h=>h.textContent.trim());
  const tocButtons=outline.map((h,i)=>{
    const b=button(labels[i],()=>go(h));
    b.title=labels[i];
    return b;
  });
  $(".toc nav").replaceChildren(...tocButtons);
  $(".sheet").classList.toggle("no-toc",!outline.length);
  jump.replaceChildren(new Option("本期目录",""),...labels.map((s,i)=>new Option(s,i)));
  jump.onchange=()=>jump.value===""?top():go(outline[Number(jump.value)]);
  let last=-2;
  const track=()=>{
    const room=pane.scrollHeight-pane.clientHeight;
    $(".progress").style.width=(room>0?100*pane.scrollTop/room:0)+"%";
    const cutoff=pane.getBoundingClientRect().top+$(".compact").offsetHeight+65;
    let active=-1;
    outline.forEach((h,i)=>{if(h.getBoundingClientRect().top<=cutoff)active=i});
    if(room>1&&pane.scrollTop>=room-1)active=outline.length-1;
    if(active===last)return;
    last=active;
    jump.value=active<0?"":String(active);
    tocButtons.forEach((b,i)=>b.setAttribute("aria-current",String(active===i)));
  };
  pane.onscroll=track;
  $("article").onclick=e=>{
    const a=e.target.closest('a[href^="#"]');
    if(!a)return;
    e.preventDefault();
    const id=a.getAttribute("href").slice(1);
    const dest=$("article").querySelector("#"+CSS.escape(id||"none"));
    if(dest)go(dest);
  };
  const hits=q?[...highlight($("h1"),q),...highlight($(".content"),q),...highlight($(".provenance .prose"),q)]:[];
  let match=-1;
  function showMatch(n) {
    if(!hits.length)return;
    hits[match]?.classList.remove("current");
    match=(n+hits.length)%hits.length;
    const mark=hits[match];
    mark.classList.add("current");
    const disclosure=mark.closest("details");
    if(disclosure)disclosure.open=true;
    $(".match-count").textContent="文内匹配　"+(match+1)+" / "+hits.length;
    if(mark.closest("h1"))top();
    else go(mark,Math.min(130,pane.clientHeight*.24));
    const wrap=mark.closest(".table-wrap");
    if(wrap) wrap.scrollLeft+=mark.getBoundingClientRect().left-wrap.getBoundingClientRect().left-30;
  }
  $(".locator").hidden=!q;
  $(".match-count").textContent="本篇无匹配，可从左侧选择报告";
  $(".back-match").onclick=()=>showMatch(match-1);
  $(".next-match").onclick=()=>showMatch(match+1);
  $(".next-match").disabled=$(".back-match").disabled=hits.length<2;
  const keyboard=e=>{
    if ((e.ctrlKey||e.metaKey)&&e.key.toLowerCase()==="k") {
      e.preventDefault();input.focus();input.select();return;
    }
    if(e.key==="Escape"){
      if(!sizePanel.hidden)menu(false);
      else if(root.classList.contains("open"))drawer(false);
      else if(q||input.value)exit();
      input.blur();return;
    }
    if(e.altKey||e.ctrlKey||e.metaKey||e.shiftKey||e.isComposing)return;
    if(e.composedPath()[0]?.matches?.("input,select,textarea,summary"))return;
    if(e.key==="/"){e.preventDefault();input.focus()}
    if(e.key==="ArrowLeft"||e.key==="ArrowRight"){
      if(e.composedPath().some(n=>n.classList?.contains("table-wrap")))return;
      e.preventDefault();move(e.key==="ArrowLeft"?data.older:data.newer);
    }
  };
  window.addEventListener("keydown",keyboard);
  const frame=requestAnimationFrame(()=>{
    top();
    if(q)showMatch(0);
    track();
  });
  return ()=>{window.removeEventListener("keydown",keyboard);cancelAnimationFrame(frame)};
}
