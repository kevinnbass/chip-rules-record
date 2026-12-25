"""Looks in the bill for what the page says it orders.
python3 -I data/recount.py FOLDER   (the folder has the files named in sources.tsv)"""
import csv,html,re,sys
from pathlib import Path
O=Path(__file__).resolve().parent.parent; F={r['source_id']:Path(sys.argv[1])/r['file'] for r in csv.DictReader(open(O/'sources.tsv',encoding='utf-8'),delimiter='\t')}; bad=[]
B=re.sub(r'\s+',' ',html.unescape(re.sub('<[^>]+>',' ',F['S6'].read_text(encoding='utf-8',errors='replace'))))
a=B.find('Maintain a technical capability to carry out the following actions'); b=B.find('Not later than 15 days after such covered entity becomes aware'); T=B[a:b]; four=[w for w in ('Stop inference','Terminate user access','Suspend access','Shut down such technology') if w in T]; print('the four things the companies must be able to do:',four); bad+=['four'] if len(four)!=4 or not 0<a<b else []
i=T.find('identified by such covered entity or the Secretary'); print('who points out a user:',T[i:i+50]); bad+=['user'] if i<0 or 'A violation of law' not in T[i:] else []
o=B.find('the Secretary may order the covered entity at issue'); print('the order may be any of them:','any of the actions described in subsection (b)(1)(A)' in B[o:o+400]); bad+=['order'] if 'any of the actions described in subsection (b)(1)(A)' not in B[o:o+400] else []
k=B[B.find('Not later than 48 hours after an order under paragraph (1)'):B.find('Administer oaths')]; print('in the part on the appeal, "covered entity":',k.count('covered entity'),'times, "user":',k.count('user'),'times'); bad+=['court'] if 'Court of Appeals' not in k or 'user' in k or k.count('covered entity')<3 else []
n=B[B.find('Notify to the extent practicable'):][:400]; print('the notice names the user:','each operator or user' in n); bad+=['notice'] if 'each operator or user' not in n else []
y=[m.start() for m in re.finditer('annually thereafter',B)]; print('annually thereafter:',len(y),'times, the first one',y[0],'signs from the start'); bad+=['year'] if not y or 'update by rule the definitions' not in B[y[0]:y[0]+200] else []
S=F['S7'].read_text(encoding='utf-8'); v=re.findall(r'<recordedVote>',S); print('votes in the bill status file:',len(v)); bad+=['votes'] if v else []
n=re.findall(r'<fullName>[^<]*\[([DR])-',S); print('members on the bill:',len(n),'Democrats',n.count('D'),'Republicans',n.count('R')); bad+=['members'] if (n.count('D'),n.count('R'))!=(15,2) else []
print('recount: PASS' if not bad else 'recount: FAIL '+'; '.join(bad))
