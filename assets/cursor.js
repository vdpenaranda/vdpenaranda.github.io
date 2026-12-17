/* DP.SYS cursor: dithered pixel arrow, dotted crosshair + x,y readout on images. No link state: links already react on hover. Fine pointers only. */
(()=>{
  if(!matchMedia('(hover:hover) and (pointer:fine)').matches)return;
  const calm=matchMedia('(prefers-reduced-motion: reduce)').matches;
  const ARROW=['1','11','121','1221','12221','122221','1222221','12222221','122222221','1222222221','12222211111','1221221','121 1221','11  1221','1    1221','     1221','      11'];
  const S=2;
  const svg=(rows,fill,stroke,id)=>{const w=Math.max(...rows.map(r=>r.length)),h=rows.length;let o='';
    rows.forEach((r,y)=>[...r].forEach((c,x)=>{if(c==='1')o+=`<rect x="${x}" y="${y}" width="1" height="1" style="fill:${stroke}"/>`;else if(c==='2')o+=`<rect x="${x}" y="${y}" width="1" height="1" style="fill:${fill}"/>`}));
    return `<svg width="${w*S}" height="${h*S}" viewBox="0 0 ${w} ${h}" shape-rendering="crispEdges" aria-hidden="true"><defs><pattern id="${id}" width="2" height="2" patternUnits="userSpaceOnUse"><rect width="2" height="2" style="fill:var(--surface-raised)"/><rect width="1" height="1" style="fill:var(--ink)"/><rect x="1" y="1" width="1" height="1" style="fill:var(--ink)"/></pattern></defs>${o}</svg>`};
  const css=`
  html.dpc,html.dpc *{cursor:none!important}
  html.dpc input,html.dpc textarea,html.dpc select,html.dpc [contenteditable=""],html.dpc [contenteditable=true]{cursor:auto!important}
  .dpc-l{position:fixed;inset:0;pointer-events:none;z-index:2147483647}
  .dpc-l>*{position:fixed;left:0;top:0;will-change:transform}
  .dpc-arrow svg{display:block;filter:drop-shadow(1px 1px 0 var(--surface-raised))}
  .dpc-x,.dpc-y,.dpc-dot,.dpc-chip{display:none}
  .dpc-l.is-img .dpc-arrow,.dpc-l.is-img .dpc-trail{display:none}
  .dpc-l.is-img .dpc-x,.dpc-l.is-img .dpc-y,.dpc-l.is-img .dpc-dot,.dpc-l.is-img .dpc-chip{display:block}
  .dpc-l.is-off>*{display:none!important}
  .dpc-l.is-down .dpc-arrow{translate:1px 1px}
  .dpc-trail{width:6px;height:6px;background:conic-gradient(var(--ink) 25%,transparent 0 50%,var(--ink) 0 75%,transparent 0) 0 0/2px 2px}
  .dpc-x{height:0;border-top:1px dotted #fbfaf6;mix-blend-mode:difference}
  .dpc-y{width:0;border-left:1px dotted #fbfaf6;mix-blend-mode:difference}
  .dpc-dot{width:9px;height:9px;margin:-5px 0 0 -5px;background:var(--key);outline:1px solid #17171c}
  .dpc-chip{background:var(--titlebar);color:#fff;font:800 12px/1 Doto,ui-monospace,monospace;letter-spacing:.12em;padding:4px 6px 3px;white-space:nowrap}`;
  const st=document.createElement('style');st.textContent=css;document.head.appendChild(st);
  const L=document.createElement('div');L.className='dpc-l is-off';L.setAttribute('aria-hidden','true');
  const mk=(c,h='')=>{const d=document.createElement('div');d.className=c;d.innerHTML=h;L.appendChild(d);return d};
  const N=calm?0:7, trail=[...Array(N)].map(()=>mk('dpc-trail'));
  const xl=mk('dpc-x'),yl=mk('dpc-y');
  const arrow=mk('dpc-arrow',svg(ARROW,'url(#dpc-d)','var(--ink)','dpc-d'));
  const dot=mk('dpc-dot'),chip=mk('dpc-chip');
  const mount=()=>{document.body.appendChild(L);document.documentElement.classList.add('dpc')};
  document.body?mount():addEventListener('DOMContentLoaded',mount);
  let lastMove=0,x=-99,y=-99,hist=[],mode='',target=null;
  const T=(el,a,b)=>el.style.transform=`translate(${a}px,${b}px)`;
  const pad=n=>String(Math.max(0,n)).padStart(3,'0');
  function update(){
    const el=document.elementFromPoint(x,y);
    let img=el&&el.closest('img,picture');
    if(img&&img.tagName==='PICTURE')img=img.querySelector('img')||img;
    const field=el&&el.closest('input,textarea,[contenteditable=""],[contenteditable=true]');
    mode=field?'off':img?'img':'';
    L.classList.toggle('is-img',mode==='img');
    L.classList.toggle('is-off',mode==='off'||x<0);
    T(arrow,x,y);
    if(mode==='img'){const r=img.getBoundingClientRect();
      xl.style.width=r.width+'px';T(xl,r.left,y);yl.style.height=r.height+'px';T(yl,x,r.top);T(dot,x,y);
      const sx=(img.naturalWidth||r.width)/r.width, sy=(img.naturalHeight||r.height)/r.height;
      chip.textContent=`X ${pad(Math.round((x-r.left)*sx))} · Y ${pad(Math.round((y-r.top)*sy))}`;
      const cw=chip.offsetWidth||120, flip=x+12+cw>r.right;T(chip,flip?x-12-cw:x+12,y+12>r.bottom-24?y-30:y+12);}
  }
  addEventListener('pointermove',e=>{if(e.pointerType!=='mouse')return;x=e.clientX;y=e.clientY;hist.unshift([x,y]);hist.length=Math.min(hist.length,N*3+1);update()},{passive:true});
  addEventListener('scroll',()=>x>=0&&update(),{passive:true});
  document.addEventListener('pointerleave',()=>{x=-99;L.classList.add('is-off')});
  document.documentElement.addEventListener('mouseleave',()=>{x=-99;L.classList.add('is-off')});
  addEventListener('pointerdown',()=>L.classList.add('is-down'));addEventListener('pointerup',()=>L.classList.remove('is-down'));
  if(N){let last=0;(function tick(t){ if(t-last>16){last=t;
      if(hist.length>1&&performance.now()-lastMove>60)hist.pop();
      trail.forEach((d,i)=>{const p=hist[(i+1)*3];if(!p||mode){d.style.opacity=0;return}
        d.style.opacity=(1-(i+1)/(N+1))*.9;const s=6-i*.6;d.style.width=d.style.height=s+'px';T(d,p[0]-2,p[1]+4)});}
    requestAnimationFrame(tick)})(0);
    addEventListener('pointermove',()=>lastMove=performance.now(),{passive:true});}
})();
