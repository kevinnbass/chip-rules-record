'use strict';
(() => {
  const id = key => document.getElementById(key);
  const all = (sel, base = document) => [...base.querySelectorAll(sel)];
  const one = (sel, base = document) => base.querySelector(sel);
  const el = (name, text = '') => {
    const node = document.createElement(name);
    node.textContent = text;
    return node;
  };
  const clean = text => text.replace(/\s+/g,' ').trim();
  const fold = value => clean(value).toLowerCase().replace(/[’‘]/g,"'").replace(/[–—]/g,'-');
  const parts = value => fold(value).split(' ').filter(Boolean);
  const chapters = all('.chapter');
  const links = all('.chapter-list a');
  const names = Object.fromEntries(all('#links a').map(a=>[a.hash.slice(1),a.lastChild.textContent.trim()]));
  const fmt = new Intl.NumberFormat('en-US',{maximumFractionDigits:6});
  const toPercent = (a,b) => fmt.format(a*100/b)+'%';
  const bar=one('.mast');
  let pending=false,active;
  function where(){
    pending=false;
    const available = Math.max(1,document.documentElement.scrollHeight-window.innerHeight);
    id('progress').style.transform='scaleX('+Math.max(0,Math.min(1,scrollY/available))+')';
    const edge=bar.offsetHeight+70;
    const current=chapters.filter(c=>c.getBoundingClientRect().top<edge).at(-1)||chapters[0];
    if(current===active)return;
    active=current;
    links.forEach(a=>{
      if(a.hash==='#'+current.id)a.setAttribute('aria-current','location');
      else a.removeAttribute('aria-current');
    });
  }
  function queue(){if(!pending){pending=true;requestAnimationFrame(where);}}
  addEventListener('scroll',queue,{passive:true});
  addEventListener('resize',queue);
  addEventListener('load',queue);
  document.fonts.ready.then(queue);

    const controls=all('#switches button');
  controls.forEach(b=>b.addEventListener('click',()=>{
    controls.forEach(a=>a.setAttribute('aria-pressed',String(a===b)));
    all('#transactions tbody tr').forEach(row=>{
      row.hidden=b.dataset.scope!=='all' && b.dataset.scope!==row.dataset.family;
    });
    queue();
  }));

  const lives=id('livesinput'), exposed=id('exposed'), answer=id('answer');
  const fraction=id('fraction'), direction=id('direction');
  const decimal=new Intl.NumberFormat('en-US',{maximumFractionDigits:9});
  let forward=false;
  function project(group){
    const pct=fraction.valueAsNumber;
    if(!Number.isFinite(pct)||pct<0||pct>100||fraction.validity.stepMismatch){
      answer.textContent='Enter a percentage from 0 to 100, with up to five decimal places.';return;
    }
    const change=Number(direction.value)*group*pct/100;
    const strong=document.createElement('strong');
    strong.textContent=decimal.format(Math.abs(change));
    const unit=Math.abs(change)===1?'death':'deaths';
    const line=change===0?'No change in deaths under this assumption.':
      (change>0?'Fewer':'Additional')+' U.S. military '+unit+' on average in a conflict of this scale.';
    answer.replaceChildren(strong,document.createTextNode(line+' The assumed total would be '+decimal.format(3200-change)+' instead of 3,200.'));
  }
  function arithmetic(){
    if(forward){project(Number(exposed.value));return;}
    const n=lives.valueAsNumber, group=Number(exposed.value);
    if(!Number.isInteger(n)||n<0||n>3200){
      answer.textContent='Enter a whole number from 0 to 3,200.';return;
    }
    if(n>group){
      answer.textContent='Out of reach under this assumption. Even preventing all '+fmt.format(group)+' deaths would save fewer than '+fmt.format(n)+' lives.';return;
    }
    const strong=document.createElement('strong');
    strong.textContent=toPercent(n,group);
    answer.replaceChildren(strong,document.createTextNode(' of the '+fmt.format(group)+' deaths in this group would have to be averted.'+
       (group===3200?'':' That is '+toPercent(n,3200)+' of all 3,200 modeled deaths.')));
  }
  function choose(active){
    forward=active;
    id('inverse').setAttribute('aria-pressed',String(!active));
    id('forward').setAttribute('aria-pressed',String(active));
    id('inverse-field').hidden=active;
    id('effect-field').hidden=id('forward-field').hidden=!active;
    id('math-prompt').textContent=active
      ?'What if the bill changed deaths in just one group? Choose the size, percentage and direction of the change.'
      :'Choose a number of lives to save. Vary how many of the 3,200 modeled deaths this policy could affect.';
    arithmetic();queue();
  }
  id('inverse').addEventListener('click',()=>choose(false));
  id('forward').addEventListener('click',()=>choose(true));
  fraction.addEventListener('input',arithmetic);
  direction.addEventListener('change',arithmetic);
  lives.addEventListener('input',arithmetic);
  exposed.addEventListener('change',arithmetic);
  arithmetic();



  const search=id('term'),topic=id('topic'),result=id('result');
  const groups=all('#documents .catalog').map((ul,n)=>{
    const title=ul.previousElementSibling;
    const entries=[...ul.children].map(li=>[li,fold(title.textContent+' '+li.textContent+' '+one('a',li).href)]);
    return {ul,title,entries,n};
  });
  const total=groups.reduce((sum,g)=>sum+g.entries.length,0);
  function updateSources(){
    const words=parts(search.value);
    let num=0;
    groups.forEach(({ul,title,entries,n})=>{
      let any=false;
      const match=topic.value===''||n===Number(topic.value);
      entries.forEach(([li,text])=>{
        const show=match&&words.every(x=>text.includes(x));
        li.hidden=!show;
        if(show){num++;any=true;}
      });
      title.hidden=ul.hidden=!any;
    });
    result.textContent=num===0?'No matches. Try another term or clear the search.':'Showing '+num+' of '+total+' source links.';
    queue();
  }
  function resetSources(){search.value='';topic.value='';updateSources();}
  search.addEventListener('input',updateSources);
  topic.addEventListener('change',updateSources);
  id('clear').addEventListener('click',()=>{resetSources();search.focus();});
  updateSources();

  function reveal(target){
    if(target.closest('#documents')&&target.closest('[hidden]'))resetSources();
    if(target.closest('#transactions')&&target.closest('[hidden]'))controls[0].click();
  }
  function onHash(){
    const target=id(location.hash.slice(1));
    if(!target)return;
    if(target.closest('[hidden]')){
      reveal(target);
      target.scrollIntoView({block:'start'});
    }
  }
  addEventListener('hashchange',onHash);
  function show(key){
    const dia=id(key);
    const open=one('dialog[open]');
    if(open&&dia!==open)open.close();
    if(!dia.open)dia.showModal();
    if(key==='finder'){id('find').focus();id('find').select();}
    if(key==='inspector')id('row-query').focus();
  }
  all('button[data-show]').forEach(b=>b.addEventListener('click',()=>show(b.dataset.show)));
  all('dialog').forEach(d=>{
    d.addEventListener('click',event=>{
      if(event.target.closest('[data-dismiss]'))d.close();
      if(event.target===d){
        const {left,right,top,bottom}=d.getBoundingClientRect();
        if(event.clientX<left||event.clientX>right||event.clientY<top||event.clientY>bottom)d.close();
      }
      const a=event.target.closest('a[href^="#"]');
      if(!a||a.hasAttribute('download'))return;
      const target=id(a.hash.slice(1));
      if(!target)return;
      d.close();
      reveal(target);
      if(!target.hasAttribute('tabindex'))target.tabIndex=-1;
      target.focus({preventScroll:true});
      if(location.hash===a.hash)target.scrollIntoView({block:'start'});
    });
  });
  addEventListener('keydown',e=>{
    if((e.metaKey||e.ctrlKey)&&e.key.toLowerCase()==='k'){
      e.preventDefault();show('finder');
    }
  });
  const find=id('find'),hits=id('hits'),defaults=[...hits.childNodes],count=id('count');
  const corpus=all('[data-find]').map(node=>{
    const dup=node.cloneNode(true);
    all('.on-paper,button',dup).forEach(e=>e.remove());
    const text=clean(dup.tagName==='TR'?[...dup.children].map(el=>el.textContent).join(' • '):dup.textContent);
    return {text,data:fold(text),anchor:node.id,chapter:node.dataset.find};
  });
  function excerpt(node,entry,needle){
    const start=entry.data.indexOf(needle),end=start+needle.length;
    const left=Math.max(0,start-66),right=Math.min(entry.text.length,Math.max(185,end+85));
    node.append((left?'…':'')+entry.text.slice(left,start),el('mark',entry.text.slice(start,end)),entry.text.slice(end,right)+(right<entry.text.length?'…':''));
  }
  const batch=25;
  function updateHits(){
    const words=parts(find.value);
    if(!words.length){
      count.textContent='Quick links';
      hits.replaceChildren(...defaults);
      return;
    }
    const results=corpus.filter(entry=>words.every(x=>entry.data.includes(x)));
    count.textContent=results.length===0?'No matches. Try another term.':results.length+' matching '+(results.length===1?'passage':'passages');
    let n=0;
    hits.replaceChildren();
    const button=el('button','Show more');
    function append(){
      button.remove();
      for(const item of results.slice(n,n+batch)){
        const a=el('a');
        a.className='hit';
        a.href='#'+item.anchor;
        a.append(el('b',names[item.chapter]));
        excerpt(a,item,words[0]);
        hits.append(a);
      }
      n+=batch;
      if(n<results.length)hits.append(button);
    }
    button.addEventListener('click',()=>{const next=n;append();hits.children[next]?.focus();});
    append();hits.scrollTop=0;
  }
  find.addEventListener('input',updateHits);
  find.addEventListener('keydown',e=>{
    if(e.key==='Enter'&&find.value.trim()){e.preventDefault();one('a',hits)?.click();}
    if(e.key==='ArrowDown'){e.preventDefault();one('a',hits)?.focus();}
  });

  const records=JSON.parse(id('rowdata').textContent);
  const rowQuery=id('row-query');
  let sheet;
  function filterRows(){
    const {head,rows}=sheet;
    const words=parts(rowQuery.value.replace(/(\d),(?=\d)/g,'$1'));
    const data=rows.filter(row=>{
      const content=fold(row.join(' '));
      return words.every(x=>content.includes(x));
    });
    id('rows-found').textContent=data.length?'Showing '+data.length+' of '+rows.length+' records':'No matching records';
    const table=el('table');
    const top=table.createTHead().insertRow();
    const special={dcas_name:'DCAS name',dcas_death_date:'DCAS date of death',dcas_roster:'DCAS roster',peak_memory_GB_per_s:'Peak bandwidth (GB/s)',incident_in_2026:'Incident in 2026'};
    const labels=head.map(h=>special[h]||h.replace(/_/g,' ').replace(/^./,s=>s.toUpperCase()));
    labels.forEach(label=>{
      const th=el('th',label);th.scope='col';top.append(th);
    });
    const body=table.createTBody();
    data.forEach(row=>{
      const tr=body.insertRow();
      row.forEach((v,k)=>{
        const td=tr.insertCell();
        const label=el('b',labels[k]);label.setAttribute('aria-hidden','true');td.append(label);
        if(v.startsWith('https://')){
          const ref=el('a',new URL(v).hostname.replace(/^www\./,''));
          ref.href=v;ref.target='_blank';ref.rel='noopener noreferrer';td.append(ref);
        }else if(head[k]==='chip_count'&&/^\d+$/.test(v)){
          td.append(fmt.format(Number(v)));td.className='digits';
        }else td.append(v||'—');
      });
    });
    const grid=id('grid');
    grid.replaceChildren(table);
    grid.scrollTop=grid.scrollLeft=0;
    grid.hidden=data.length===0;
  }
  rowQuery.addEventListener('input',filterRows);
  all('[data-view]').forEach(b=>b.addEventListener('click',()=>{
    const filename=b.dataset.view;
    sheet=records[filename];
    id('sheet-name').textContent=sheet.label.replace(/^(View |Compare )?(the )?/,'').replace(/^./,s=>s.toUpperCase());
    id('sheet-link').href='data/'+filename;
    id('sheet-link').download=filename;
    rowQuery.value='';
    filterRows();show('inspector');
  }));
  let feedback;
  async function share(key){
    const url=new URL(one('link[rel="canonical"]').href);
    if(location.protocol==='https:'&&location.origin===url.origin)url.pathname=location.pathname.replace(/\/index\.html$/,'/');
    url.hash=key==='top'?'':key;
    url.search='';
    try{
      await navigator.clipboard.writeText(url.toString());
      clearTimeout(feedback);
      id('notice').textContent='Link copied';
      feedback=setTimeout(()=>{id('notice').textContent='';},2200);
    }catch{
      window.prompt('Copy this link',url.toString());
    }
  }
  all('button[data-anchor]').forEach(b=>b.addEventListener('click',()=>share(b.dataset.anchor)));
  document.documentElement.classList.add('enhanced');
  onHash();where();
})();
