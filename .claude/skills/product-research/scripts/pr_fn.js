(async()=>{
  const acct = location.pathname.split('/')[1];
  const sleep=ms=>new Promise(r=>setTimeout(r,ms));
  for (let w=0; w<24 && !document.querySelector('header') && !/no está disponible|isn't available|no existe/i.test(document.body.innerText); w++) await sleep(500);
  const clean=u=>{try{if(!u)return '';if(u.includes('l.instagram.com')){u=new URL(u).searchParams.get('u')||u}const x=new URL(u,location.origin);return x.host+x.pathname+(x.search||'')}catch(e){return ''}};
  const h = document.querySelector('header');
  const reels = new Map();
  for (let w=0; w<12 && document.querySelectorAll('a[href*="/reel/"]').length==0 && h; w++) await sleep(500);
  let quietos=0, prev=-1;
  for (let i=0; i<14 && quietos<2; i++) {
    document.querySelectorAll('a[href*="/reel/"]').forEach(a=>{const m=a.getAttribute('href').match(/\/reel\/([^/]+)/); if(m && !reels.has(m[1])) {const t=a.innerText.replace(/\n/g,' '); const mm=t.match(/([\d.,]+)\s*(M|mil|K)/); let img=''; if(mm && (mm[2]=='M' || parseFloat(mm[1].replace(',','.'))>=50)){const im=a.querySelector('img'); img=im?im.src:''} reels.set(m[1], [t, !!a.querySelector('svg[aria-label*="ijad"],svg[aria-label*="inned"]'), img])}});
    if (reels.size==prev) quietos++; else quietos=0; prev=reels.size;
    window.scrollBy(0, 3000); await sleep(1200);
  }
  const fol = h ? ([...h.querySelectorAll('[title]')].map(e=>e.getAttribute('title')).filter(t=>/^[\d.,]+$/.test(t))[0]||'') : '';
  const links = h ? [...h.querySelectorAll('a')].map(a=>clean(a.getAttribute('href'))).filter(u=>u && !u.startsWith('www.instagram.com')) : [];
  const db = JSON.parse(localStorage.pr_perf||'{}');
  db[acct] = {head: h ? h.innerText.slice(0,800) : 'NO DISPONIBLE', fol_title: fol, links, reels:[...reels.entries()].map(([c,[v,p,im]])=>[c,v,p,im]), t: Date.now()};
  localStorage.pr_perf = JSON.stringify(db);
  return acct+':'+reels.size+':'+fol;
})()