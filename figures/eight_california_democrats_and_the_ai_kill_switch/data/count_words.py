"""Counts the words of CARD__v3.png again in the report to the governor, page by page.
python3 -IB data/count_words.py report.pdf   (the file named S5 in sources.tsv; needs pdftotext)
Any letter case; plurals and footnotes count. The last line is `words: PASS` if the table holds."""
import csv,hashlib,re,subprocess,sys
from pathlib import Path
O=Path(__file__).resolve().parent.parent; T=O/'tables/the_report_words.tsv'; F=Path(sys.argv[1])
rd=lambda p:list(csv.DictReader(open(p,encoding='utf-8'),delimiter='\t',quoting=csv.QUOTE_NONE))
WORDS=[('shutdown','shutdown',r'shutdown'),('shut down','shut down',r'shut\s+down'),('startup or start-up','startup, start-up, start up',r'start[\s-]*up'),('small business','small business, small businesses, smaller businesses',r'small(?:er|est)?[\s-]*business'),('small company','small company, small companies, smaller companies',r'small(?:er|est)?[\s-]*compan'),('entrepreneur','entrepreneur, entrepreneurs',r'entre-?\s*preneur')]
want=next(r['sha256_of_the_saved_file'] for r in rd(O/'sources.tsv') if r['source_id']=='S5')
if hashlib.sha256(F.read_bytes()).hexdigest()!=want: sys.exit('words: FAIL another version of the report')
clean=lambda s:re.sub(r'\s+',' ',re.sub('[\u200b\u00ad\ufeff]','',s)); raw=subprocess.run(['pdftotext','-raw',str(F),'-'],check=True,capture_output=True).stdout.decode('utf-8').split('\f')[:-1]
# control: every pattern finds its word in a sentence that has it
c='We help a small business, two smaller businesses, an entrepreneur, a small company, a start-up. Shut down. Shutdown.'; assert [len(re.findall(x,c,re.I)) for *_,x in WORDS]==[1,1,1,2,1,1]
if len(raw)!=85 or any(len(clean(p))<100 for p in raw): sys.exit('words: FAIL the pages')
out=['word\tforms_counted\ttimes\tpages_of_the_pdf']
for n,forms,x in WORDS:
    P=[(i+1,len(re.findall(x,clean(p),re.I))) for i,p in enumerate(raw)]; P=[(i,k) for i,k in P if k]; k=sum(k for _,k in P)
    if k!=len(re.findall(x,clean(' '.join(raw)),re.I)): sys.exit('words: FAIL a word across two pages: '+n)
    print(n,k); out.append('\t'.join([n,forms,str(k),', '.join(f'{i} ({k})' if k>1 else str(i) for i,k in P) or '-']))
text='\n'.join(out)+'\n'
if '--write' in sys.argv: T.write_text(text,encoding='utf-8')
ok=T.read_text(encoding='utf-8')==text; print('words: PASS' if ok else 'words: FAIL'); sys.exit(0 if ok else 1)
