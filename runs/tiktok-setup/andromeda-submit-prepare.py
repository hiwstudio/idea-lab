from pathlib import Path
from datetime import datetime,timezone
import json
root=Path(r'C:\Users\ALLTRON\channel\Tiktok\throughcut');stage=Path(__file__).resolve().parent
p=root/'publishing/queue.json';q=json.loads(p.read_text(encoding='utf-8-sig'));j=next(x for x in q['jobs'] if x['content_id']=='cox-andromeda-time-travel')
assert j['status']=='prepared' and not j.get('submit_attempt_started_utc'), 'Submission already attempted; inspect Studio instead of retrying'
assert not j['publication_authorization_pending'] and j.get('ai_disclosure_owner_choice'), 'Authorization/disclosure choice missing'
now=datetime.now(timezone.utc).isoformat();j['status']='unknown';j['submit_attempt_started_utc']=now
p.write_text(json.dumps(q,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
with (root/'publishing/post-log.jsonl').open('a',encoding='utf-8') as f:f.write(json.dumps({'time_utc':now,'job_id':j['job_id'],'event':'submission_attempt_started','status':'unknown','ai_disclosure_owner_choice':j['ai_disclosure_owner_choice']})+'\n')
expr="(()=>{const expected="+json.dumps(j['caption'])+";const e=document.querySelector('[contenteditable=true].public-DraftEditor-content');if(e?.innerText.trim()!==expected)throw Error('Caption mismatch');const text=document.body.innerText;if(!text.includes('throughcut-cox-andromeda-time-travel-short-final.mp4')||!text.includes('Uploaded')||!text.includes('Everyone'))throw Error('Media/upload/visibility check failed');const b=document.querySelector('button[data-e2e=post_video_button]');if(!b||b.disabled)throw Error('Post unavailable');b.click();return {clickedOnce:true}})()"
(stage/'andromeda-submit.json').write_text(json.dumps({'account':'throughcut','action':'evaluate','expression':expr,'snapshot':True,'waitMs':6000},ensure_ascii=False),encoding='utf-8')
print('Single submission checkpoint recorded; final-click payload prepared.')
