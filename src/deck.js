const sl=[...document.querySelectorAll('.slide')];
let i=Math.min(sl.length-1,Math.max(0,(parseInt(location.hash.slice(1))||1)-1));
const deck=document.getElementById('deck'),nt=document.getElementById('notes'),toc=document.getElementById('toc');
toc.innerHTML=sl.map((s,k)=>`<a href="#${k+1}" data-k="${k}">${k+1}. ${s.dataset.t}</a>`).join('');
toc.addEventListener('click',ev=>{const a=ev.target.closest('a');if(!a)return;ev.preventDefault();go(+a.dataset.k);toc.classList.remove('on')});
function fit(){const s=Math.min(innerWidth/1920,innerHeight/1080);deck.style.transform=`translate(-50%,-50%) scale(${s})`}
function go(n){
  i=Math.max(0,Math.min(sl.length-1,n));
  sl.forEach((x,k)=>{x.classList.toggle('on',k===i);const v=x.querySelector('video');if(v){if(k===i){v.currentTime=0;v.play().catch(()=>{})}else v.pause()}});
  nt.innerHTML='<b>'+(i+1)+' / '+sl.length+'</b>　'+NOTES[i];
  toc.querySelectorAll('a').forEach((a,k)=>a.classList.toggle('cur',k===i));
  history.replaceState(null,'','#'+(i+1));
}
addEventListener('keydown',ev=>{
  const k=ev.key;
  if(['ArrowRight','ArrowDown',' ','PageDown','Enter'].includes(k)){go(i+1);ev.preventDefault()}
  else if(['ArrowLeft','ArrowUp','PageUp','Backspace'].includes(k)){go(i-1);ev.preventDefault()}
  else if(k==='Home')go(0);else if(k==='End')go(sl.length-1);
  else if(k==='n'||k==='N')nt.classList.toggle('on');
  else if(k==='g'||k==='G')toc.classList.toggle('on');
  else if(k==='Escape')toc.classList.remove('on');
  else if(k==='f'||k==='F'){document.fullscreenElement?document.exitFullscreen():document.documentElement.requestFullscreen()}
  else if(k==='p'||k==='P')print();
});
addEventListener('click',ev=>{if(ev.target.closest('#notes,#toc,video:not(.bgv)'))return;go(ev.clientX<innerWidth/3?i-1:i+1)});
let tx=null;addEventListener('touchstart',ev=>{tx=ev.touches[0].clientX},{passive:true});
addEventListener('touchend',ev=>{if(tx===null)return;const d=ev.changedTouches[0].clientX-tx;if(Math.abs(d)>50)go(d<0?i+1:i-1);tx=null});
addEventListener('resize',fit);fit();go(i);requestAnimationFrame(()=>document.body.classList.add('ready'));

// 학생 이름은 teams.local.js(저장소에 없음)가 있을 때만 채운다
(()=>{const s=document.createElement('script');s.src='teams.local.js';s.onload=()=>(window.TEAMS||[]).forEach((t,k)=>{const b=document.querySelector(`[data-team="${k+1}"]`);if(b)t.forEach(n=>{const p=document.createElement('p');p.textContent=n;if(n[0]==='+')p.className='d';b.append(p)})});document.head.append(s)})();
