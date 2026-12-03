const fs = require('node:fs');
const path = require('node:path');
const registry = JSON.parse(fs.readFileSync('C:/Users/ALLTRON/channel/Tiktok/workspace/registry/accounts.json','utf8'));
const job = JSON.parse(fs.readFileSync(process.argv[2],'utf8'));
const account = registry.accounts.find(a=>a.slug === job.account);
if (!account || account.port !== 9401 || account.slug !== 'throughcut') throw Error('Pilot account/port mismatch');
const endpoint = `http://127.0.0.1:${account.port}`;
async function main() {
  const targets = await (await fetch(endpoint+'/json/list')).json();
  const target = job.targetId ? targets.find(t=>t.id === job.targetId) : targets.find(t=>t.type==='page' && /^https:\/\/(www\.)?tiktok.com\//.test(t.url));
  if (!target) throw Error('No selected TikTok page');
  const socket = new WebSocket(target.webSocketDebuggerUrl);
  await new Promise((r,j)=>{socket.addEventListener('open',r,{once:true});socket.addEventListener('error',j,{once:true});});
  let id=0; const pending=new Map(); const events=[];
  socket.addEventListener('message', e=>{const m=JSON.parse(e.data);if(m.id){const p=pending.get(m.id);if(p){pending.delete(m.id);m.error?p.reject(Error(m.error.message)):p.resolve(m.result);}}else events.push(m);});
  const send=(method,params={})=>new Promise((resolve,reject)=>{const rid=++id;pending.set(rid,{resolve,reject});socket.send(JSON.stringify({id:rid,method,params}));setTimeout(()=>{if(pending.has(rid)){pending.delete(rid);reject(Error('Timeout '+method));}},15000).unref();});
  const evaluate=async expression=>{const r=await send('Runtime.evaluate',{expression,returnByValue:true,userGesture:true,awaitPromise:true});if(r.exceptionDetails)throw Error(r.exceptionDetails.text);return r.result.value;};
  try {
    if(job.action==='navigate') { if(!/^https:\/\/www.tiktok.com\//.test(job.url))throw Error('TikTok URLs only');await send('Page.navigate',{url:job.url}); }
    else if(job.action==='evaluate') console.log(JSON.stringify(await evaluate(job.expression),null,2));
    else if(job.action==='upload') {
      if(!fs.existsSync(job.file))throw Error('Media missing');
      await send('Page.enable');await send('Page.setInterceptFileChooserDialog',{enabled:true});
      const clicked=await evaluate(job.expression);if(!clicked)throw Error('Observed upload control missing');
      const start=Date.now();while(!events.find(e=>e.method==='Page.fileChooserOpened')){if(Date.now()-start>10000)throw Error('Native chooser did not open');await new Promise(r=>setTimeout(r,100));}
      const chooser=events.find(e=>e.method==='Page.fileChooserOpened');
      await send('DOM.setFileInputFiles',{files:[job.file],backendNodeId:chooser.params.backendNodeId});
      await send('Page.setInterceptFileChooserDialog',{enabled:false});console.log('Native chooser selected the requested master.');
    }
    else if(job.action==='fill') {
      const focused=await evaluate(job.expression);if(!focused)throw Error('Observed editor not found');
      await send('Input.dispatchKeyEvent',{type:'keyDown',key:'a',code:'KeyA',modifiers:2,windowsVirtualKeyCode:65});
      await send('Input.dispatchKeyEvent',{type:'keyUp',key:'a',code:'KeyA',modifiers:2,windowsVirtualKeyCode:65});
      await send('Input.insertText',{text:job.text});
    }
    else if(job.action==='close-browser') {await send('Browser.close'); console.log('Dedicated browser received graceful close.');return;}
    else if(job.action!=='inspect') throw Error('Unsupported action');
    if(job.waitMs)await new Promise(r=>setTimeout(r,Math.min(job.waitMs,8000)));
    if(job.action!=='evaluate' || job.snapshot) console.log(JSON.stringify(await evaluate(`({url:location.href,title:document.title,text:document.body.innerText.slice(0,22000),links:[...document.querySelectorAll('a[href]')].filter(e=>e.getBoundingClientRect().width>0).map(e=>({text:e.innerText,href:e.getAttribute('href'),'data-e2e':e.getAttribute('data-e2e')})).slice(0,90),controls:[...document.querySelectorAll('button,input,textarea,[contenteditable=true],[role=switch],[role=checkbox]')].filter(e=>e.getBoundingClientRect().width>0).map(e=>({tag:e.tagName,text:e.innerText?.slice(0,160),type:e.type,placeholder:e.getAttribute('placeholder'),role:e.getAttribute('role'),checked:e.checked,aria:e.getAttribute('aria-label'),e2e:e.getAttribute('data-e2e'),className:e.className})).slice(0,100)})`),null,2));
    if(job.screenshot){const p=path.resolve(job.screenshot);const shot=await send('Page.captureScreenshot',{format:'png'});fs.writeFileSync(p,Buffer.from(shot.data,'base64'));console.log('Screenshot saved: '+p);}
  } finally { socket.close(); }
}
main().catch(e=>{console.error(e.message);process.exitCode=1});
