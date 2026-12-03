from pathlib import Path
from datetime import datetime,timezone
import json,hashlib
root=Path(r'C:\Users\ALLTRON\channel\Tiktok\throughcut');stage=Path(__file__).resolve().parent
p=root/'publishing/queue.json';q=json.loads(p.read_text(encoding='utf-8-sig'));j=next(x for x in q['jobs'] if x['content_id']=='cox-andromeda-time-travel')
assert j['status']=='prepared' and not j.get('submit_attempt_started_utc'), 'Already attempted; inspect Studio before retry'
assert hashlib.sha256(Path(j['media_path']).read_bytes()).hexdigest()==j['media_sha256']
j['publication_authorization_pending']=False;j['authorization']='Owner explicitly requested upload of the Brian Cox Andromeda Short with the prepared caption in this chat, 2026-10-17.';j['settings']['visibility']='Everyone';j['settings']['schedule']='Now'
p.write_text(json.dumps(q,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
jobs={
'andromeda-identity':{'action':'navigate','url':'https://www.tiktok.com/@throughcut_?lang=en','waitMs':4000},
'andromeda-studio':{'action':'navigate','url':'https://www.tiktok.com/tiktokstudio/upload?from=webapp&lang=en&tab=video','waitMs':4000},
'andromeda-upload':{'action':'upload','file':j['media_path'],'expression':"(()=>{const e=document.querySelector('button[data-e2e=select_video_button]');if(!e)return false;e.click();return true})()",'waitMs':6000},
'andromeda-caption':{'action':'fill','text':j['caption'],'expression':"(()=>{const e=document.querySelector('[contenteditable=true].public-DraftEditor-content');if(!e)return false;e.focus();return true})()",'waitMs':500},
'andromeda-status':{'action':'evaluate','expression':"({url:location.href,text:document.body.innerText.slice(0,14000),links:[...document.querySelectorAll('a[href]')].filter(e=>e.getBoundingClientRect().width>0).map(e=>({text:e.innerText,href:e.getAttribute('href')}))})",'screenshot':str(root/'qa/andromeda-status.png')},
}
for name,job in jobs.items():job['account']='throughcut';(stage/(name+'.json')).write_text(json.dumps(job,ensure_ascii=False),encoding='utf-8')
print('Authorization recorded; exact approved master hash verified; action payloads prepared.')
