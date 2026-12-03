from pathlib import Path
from datetime import datetime, timezone
import json, hashlib
root = Path(r'C:\Users\ALLTRON\channel\Tiktok')
now = datetime.now(timezone.utc).isoformat()
p = root/'workspace/registry/accounts.json'
r = json.loads(p.read_text(encoding='utf-8-sig')); a=r['accounts'][0]
assert a['slug']=='throughcut' and a['port']==9401
a.update(handle='@throughcut_',profile_url='https://www.tiktok.com/@throughcut_',status='ready_for_post_test',identity_verified_at=now,login_persistence_verified_at=now)
p.write_text(json.dumps(r,indent=2)+'\n',encoding='utf-8')
p=root/'workspace/registry/accounts.md'; s=p.read_text(encoding='utf-8'); s=s.replace('Pending owner login | awaiting_login','@throughcut_ | ready_for_post_test'); s+='\nIdentity and login persistence verified 2026-10-17 by visible own-profile controls before and after a graceful dedicated-browser restart. Evidence: throughcut/qa/identity-after-restart.png and identity-persistence-verification.txt. Posting verification pending.\n'; p.write_text(s,encoding='utf-8')
p=root/'throughcut/profile.md';s=p.read_text(encoding='utf-8').replace('pending visible owner login verification; do not assume @throughcut.','@throughcut_ — https://www.tiktok.com/@throughcut_ (own-profile verified 2026-10-17).').replace('Status: awaiting_login','Status: ready_for_post_test').replace('Identity verification / persistence test / first upload: pending.','Identity and login persistence: verified 2026-10-17 before/after a full dedicated-browser restart. First upload: pending test.'); p.write_text(s,encoding='utf-8')
media=Path(r'C:\Users\ALLTRON\channel\channels\throughcut\completed-shorts\throughcut-tyson-definition-discipline-short-final.mp4')
digest=hashlib.sha256(media.read_bytes()).hexdigest()
assert digest=='e6c34abaac00a38e280cb24976a55a6b7a1063b9143c81a98ccafb167ec31c83'
caption='Mike Tyson on discipline: doing what you hate to do, but doing it like you love it. From The Joe Rogan Experience #1532. #MikeTyson #Discipline #Throughcut'
job={'job_id':'throughcut-tiktok-tyson-definition-discipline-20261017','content_id':'tyson-definition-discipline','account':'throughcut','handle':'@throughcut_','media_path':str(media),'media_sha256':digest,'runtime_seconds':28.33,'caption':caption,'audio':'existing approved master audio; no extra track','cover':'existing video frame; no new artwork','settings':{'visibility':'Everyone','schedule':'Now','ai_disclosure':'owner-managed; do not change'},'authorization':'Owner requested a TikTok posting test and selected Mike Tyson — Definition of Discipline (28.3s) in this chat, 2026-10-17.','status':'prepared','created_at_utc':now,'post_id':None,'post_url':None,'verification_evidence':[]}
p=root/'throughcut/publishing/queue.json';q=json.loads(p.read_text());assert not q['jobs'], 'Queue is not empty; inspect before preparing another attempt';q['jobs']=[job];p.write_text(json.dumps(q,indent=2)+'\n',encoding='utf-8')
(root/'throughcut/publishing/tyson-definition-discipline-caption.txt').write_text(caption+'\n',encoding='utf-8')
with (root/'throughcut/publishing/post-log.jsonl').open('a',encoding='utf-8') as f:f.write(json.dumps({'time_utc':now,'job_id':job['job_id'],'event':'prepared','media_sha256':digest,'authorization':job['authorization']})+'\n')
print(json.dumps({'handle':a['handle'],'login_persistence_verified':True,'selected_media':media.name,'sha256':digest,'caption':caption},indent=2))
