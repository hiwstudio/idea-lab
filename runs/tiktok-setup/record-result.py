from pathlib import Path
from datetime import datetime, timezone
import json, sys, shutil
root=Path(r'C:\Users\ALLTRON\channel\Tiktok'); acct=root/'throughcut'; now=datetime.now(timezone.utc).isoformat()
status=sys.argv[1] if len(sys.argv)>1 else 'under_review'
assert status in ('under_review','published')
url='https://www.tiktok.com/@throughcut_/video/7697631167998135574'
p=acct/'publishing/queue.json';q=json.loads(p.read_text());j=q['jobs'][0];assert j['content_id']=='tyson-definition-discipline'
j.update(status=status,post_id='7697631167998135574',post_url=url,last_verified_at_utc=now,visibility=('Everyone' if status=='published' else 'Only me (temporary platform review)'))
j['verification_evidence']=['qa/identity-after-restart.png','qa/identity-persistence-verification.txt','qa/tyson-prepost.png','qa/tyson-post-status.png']
if status=='published':j['published_verified_at_utc']=now
p.write_text(json.dumps(q,indent=2)+'\n',encoding='utf-8')
with (acct/'publishing/post-log.jsonl').open('a',encoding='utf-8') as f:f.write(json.dumps({'time_utc':now,'job_id':j['job_id'],'event':'studio_verification','status':status,'post_id':j['post_id'],'post_url':url,'visibility':j['visibility'],'submission_attempts':1})+'\n')
p=root/'workspace/registry/accounts.json';r=json.loads(p.read_text());a=r['accounts'][0];a['status']='active' if status=='published' else 'review_pending';a['submission_workflow_verified_at']=now
if status=='published':a['posting_workflow_verified_at']=now
p.write_text(json.dumps(r,indent=2)+'\n',encoding='utf-8')
p=root/'workspace/registry/accounts.md';s=p.read_text(encoding='utf-8').replace('ready_for_post_test','active' if status=='published' else 'review_pending').replace('review_pending','active' if status=='published' else 'review_pending');s=s.replace('Posting verification pending.',f'First submission accepted; current result: {status}. Post: {url}.');p.write_text(s,encoding='utf-8')
p=acct/'profile.md';s=p.read_text(encoding='utf-8').replace('Status: ready_for_post_test','Status: '+a['status']).replace('Status: review_pending','Status: '+a['status']).replace('First upload: pending test.',f'First upload: Tyson Definition of Discipline, {url}; {status}.');p.write_text(s,encoding='utf-8')
p=acct/'docs/decisions.md';s=p.read_text(encoding='utf-8');marker='## 2026-10-17 — Login persistence and first posting test'
if marker not in s:s+=f'\n{marker}\n\n**Decision:** Verified @throughcut_ by own-profile controls before and after a graceful browser restart on 9401. Owner selected the original 28.33-second Tyson Short for the first post.\n**Evidence:** Approved master SHA-256 {j["media_sha256"]}; native Studio file chooser, source-credit caption and Now/Everyone composer settings. AI disclosure left untouched, owner-managed. Submitted once.\n**Result:** TikTok accepted post {j["post_id"]}; initially under review with temporary Only me. Check queue/post-log for current verified state before any retry. No YouTube upload performed.\n'
p.write_text(s,encoding='utf-8')
print(json.dumps({'status':status,'url':url,'visibility':j['visibility'],'submission_attempts':1},indent=2))
