{
const R=s=>s.replace(/the Voice|the call within/g,m=>`<span class="imo-hl">${m}</span>`);
const lyr=[
["Verse 1","Forever, the ever-enduring Voice\nThe Spirit, the Voice, the Voice&nbsp;—\nthe Spirit, the enduring Voice"],
["Verse 3","Summoned from the unseen, the Voice endures\nThe Spirit, the Voice, the Voice&nbsp;—\nthe Spirit, the enduring Voice"],
["Verse 7","He will endure, the Spirit, the Voice\nThe Spirit, the Voice, the call within, the call within\nSummoned from the unseen, the Voice endures"]];
document.getElementById('lyr').innerHTML=lyr.map(([n,t])=>`<div class="dc-v"><span class="dp-micro">${n}</span><p>${R(t).replace(/\n/g,'<br>')}</p></div>`).join('')+`<div class="dc-v"><span class="dp-micro">Verses 2, 4, 5, 6</span><p>The same lines return. Verses 2 and 6 centre on ${R('the call within')}, verse 4 opens with "Hear!", and verse 5 repeats ${R('the Voice')} three times.</p></div>`;
const echo=[
["e lis'hi","Lisan","Arabic: tongue, voice. As in Lisan al-Gaib.","the Voice",4],
["a-than","adhan","Arabic: the call to prayer","the call",3],
["shun","šun","Romani: listen!","hear!",3],
["dim-","dā'im","Arabic: everlasting","to endure, forever",2]];
document.getElementById('echo').innerHTML=echo.map(([w,s,d,m,c])=>`<div class="dc-echo"><div class="w">${w}</div><div class="dc-ar"></div><div class="s">${s}<small>${d}</small></div><div class="m">"${m}"<div class="dc-conf" role="img" aria-label="confidence ${c} of 5">${[1,2,3,4,5].map(k=>`<i class="${k<=c?'on':''}"></i>`).join('')}</div></div></div>`).join('');
const LV=[0.535,0.396,0.522,0.532,0.488,0.316,0.465,0.502,0.406,0.506,0.479,0.534,0.64,0.669,0.614,0.578,0.507,0.633,0.67,0.69,0.89,0.885,0.946,0.902,0.817,0.838,0.841,0.846,0.819,0.902,0.907,0.856,0.922,0.908,0.918,0.927,0.966,0.945,0.915,0.899,0.992,0.955,0.934,1,0.944,0.933,0.999,0.96,0.953,0.998,0.972,0.937,0.994,0.937,0.962,0.871,0.696,0.308,0,0],DUR=154;
document.getElementById('arc').innerHTML=LV.map(v=>`<i class="${v>=.93?'hot':''}" style="height:${Math.max(2,v*100).toFixed(1)}%"></i>`).join('');
{const arc=document.getElementById('arc'),bars=[...arc.children];
if(!matchMedia('(prefers-reduced-motion: reduce)').matches){const ph=document.createElement('span');ph.className='dc-ph';ph.setAttribute('aria-hidden','true');arc.append(ph);
const D=DUR*1000,H=2500,tc=document.getElementById('tc'),mm=x=>Math.floor(x/60)+':'+String(Math.floor(x%60)).padStart(2,'0');let t0=null,last=-1;
const f=ts=>{if(t0===null)t0=ts;const p=Math.min(1,((ts-t0)%(D+H))/D),k=Math.ceil(p*bars.length);ph.style.left=`calc(${(p*100).toFixed(2)}% - 1px)`;tc.textContent='▶ '+mm(p*DUR)+' / 2:34';if(k!==last){bars.forEach((b,i)=>b.classList.toggle('off',i>=k));last=k}requestAnimationFrame(f)};requestAnimationFrame(f)}}
const steps=[
["No words to decode","An unknown language lets the voice land as pure emotion. Your mind fills in the meaning."],
["Repetition","Refrains like \"the Voice\" return again and again. Your guard drops, as in a mantra."],
["The long build","One hum swells to a crowd. Anticipation climbs and dopamine starts to flow."],
["One becomes many","New voices joining are a common trigger for chills. The body reads it as belonging."],
["Awe","Beauty mixed with menace: devotion that is also a holy war. The chill lands."]];
document.getElementById('steps').innerHTML=steps.map(([h,p],i)=>`<li><span class="dp-numeral">${String(i+1).padStart(2,'0')}</span><div><b>${h}</b><p>${p}</p></div></li>`).join('');
{const B=[["Sub-bass, under 60 Hz","var(--ink)"],["Bass, 60–250 Hz","var(--accent)"],["Low mids, 250 Hz–1 kHz","var(--select)"],["Mids, 1–4 kHz","var(--key)"],["Highs, 4–11 kHz","var(--line-soft)"]];
const D=[[31.4,67,1.6,0,0],[5.3,83.2,11.4,.1,0],[19.1,70.8,9.5,.5,0],[4.2,89.8,5.8,.2,0],[8.9,80.6,10.1,.4,.1],[61.4,28.9,5.2,3.6,.8],[51.8,43.8,3.6,.6,.3],[31.7,54.7,9.5,3.1,1],[25.7,55.8,12.1,4.4,2],[26.6,34.9,25.5,11.1,1.9],[16.7,28.7,35.2,15.6,3.8],[17.8,30.9,33.1,14.3,3.9],[14.6,36.8,30,13.6,4.9],[27.4,50.3,15,6.5,.7],[46.9,49.5,2.5,1.1,.1]];
document.getElementById('dcsp').innerHTML=D.map((r,i)=>{const t=r.reduce((a,b)=>a+b,0);return `<div title="${Math.floor(i/6)}:${String(i*10%60).padStart(2,'0')}">${r.map((v,k)=>`<span style="height:${(v/t*100).toFixed(1)}%;background:${B[k][1]}"></span>`).join('')}</div>`}).join('');
document.getElementById('dctx').innerHTML=D.map((_,i)=>`<span>${Math.floor(i/6)}:${String(i*10%60).padStart(2,'0')}</span>`).join('');
document.getElementById('dcsec').innerHTML=[["Opening",5],["Drop",1],["Drums",3],["Chant",4],["Out",2]].map(([n,c])=>`<span style="grid-column:span ${c}">${n}</span>`).join('');
document.getElementById('dclg').innerHTML=B.map(([n,c])=>`<li><span class="imo-sw" style="background:${c}"></span>${n}</li>`).join('');}
const use=[
["Gives feeling a shape","A rising chant turns a vague inner surge into something with a beginning and a peak."],
["Lends courage","A war chant is built to rouse. We borrow that energy for our own battles."],
["Makes you part of something","Alone in headphones, a crowd of voices still tells the body it belongs."],
["Holds memory","The song will later replay the place and the mood where you first heard it."],
["Opens the sacred","It brings the reverence of ritual, with or without belief."]];
document.getElementById('use').innerHTML=use.map(([b,t])=>`<li><b>${b}.</b> ${t}</li>`).join('');
}
