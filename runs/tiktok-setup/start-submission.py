from pathlib import Path
from datetime import datetime, timezone
import json
root=Path(r'C:\Users\ALLTRON\channel\Tiktok\throughcut\publishing')
p=root/'queue.json'; q=json.loads(p.read_text()); j=q['jobs'][0]
assert j['content_id']=='tyson-definition-discipline' and j['status']=='prepared' and not j.get('submit_attempt_started_utc'), 'Submission already attempted; inspect Studio instead of retrying'
now=datetime.now(timezone.utc).isoformat();j['status']='unknown';j['submit_attempt_started_utc']=now
p.write_text(json.dumps(q,indent=2)+'\n',encoding='utf-8')
with (root/'post-log.jsonl').open('a',encoding='utf-8') as f:f.write(json.dumps({'time_utc':now,'job_id':j['job_id'],'event':'submission_attempt_started','status':'unknown','note':'Checkpoint before one final Post click; verify Studio before any retry.'})+'\n')
print('Single submission checkpoint recorded.')
