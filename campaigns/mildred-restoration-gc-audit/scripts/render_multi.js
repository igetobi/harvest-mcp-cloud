const { chromium } = require('playwright');
const fs=require('fs');
const [,, inFile, outFile, conc]=process.argv;
const doms=fs.readFileSync(inFile,'utf8').split('\n').filter(Boolean);
const done=new Set(); if(fs.existsSync(outFile)) for(const l of fs.readFileSync(outFile,'utf8').split('\n')) { try{done.add(JSON.parse(l).domain)}catch(e){} }
const todo=doms.filter(d=>!done.has(d)); console.log('todo',todo.length);
(async()=>{
  const browser=await chromium.launch();
  const ctx=await browser.newContext({viewport:{width:1280,height:900}});
  await ctx.route('**/*',r=>{const t=r.request().resourceType(); (t==='image'||t==='font'||t==='media')?r.abort():r.continue();});
  let i=0,n=0; const out=fs.createWriteStream(outFile,{flags:'a'});
  async function worker(){
    while(i<todo.length){
      const d=todo[i++]; const rec={domain:d,status:null,final:'',error:'',title:'',meta:'',headings:[],links:[],text:'',via:'playwright'};
      const page=await ctx.newPage();
      try{
        const resp=await (async()=>{let last=null; for (const u of ['https://'+d,'https://www.'+d,'http://www.'+d,'http://'+d]) { try { const rr=await page.goto(u,{timeout:30000,waitUntil:'domcontentloaded'}); last=rr; if(rr && rr.status()<400) return rr; } catch(e){ last=last; } } return last; })();
        await page.waitForTimeout(2500);
        rec.status=resp?resp.status():null; rec.final=page.url();
        const data=await page.evaluate(()=>{
          const t=s=>[...document.querySelectorAll(s)].map(e=>e.innerText.replace(/\s+/g,' ').trim()).filter(Boolean);
          const meta=[...document.querySelectorAll('meta')].filter(m=>['description','og:description','keywords','og:title'].includes((m.getAttribute('name')||m.getAttribute('property')||'').toLowerCase())).map(m=>m.content).filter(Boolean);
          return {title:document.title,meta:[...new Set(meta)].join(' | ').slice(0,600),headings:[...new Set(t('h1,h2,h3'))].slice(0,25).map(x=>x.slice(0,140)),links:[...new Set(t('a'))].filter(x=>x.length>2&&x.length<60).slice(0,90),text:document.body?document.body.innerText.replace(/\s+/g,' ').slice(0,5000):''};
        });
        Object.assign(rec,data);
        if(rec.status&&rec.status>=400) rec.error='http '+rec.status;
      }catch(e){ rec.error=(e.message||'err').split('\n')[0].slice(0,80); }
      await page.close().catch(()=>{});
      out.write(JSON.stringify(rec)+'\n'); n++; if(n%50==0) console.log(n+'/'+todo.length);
    }
  }
  await Promise.all(Array.from({length:+conc||8},worker));
  await browser.close(); out.end(); console.log('DONE',n);
})();
