import json,sys,collections,re,math,os,hashlib,time,subprocess,io,csv,zipfile,random,urllib.parse
from pathlib import Path
def get(url):
    cache=Path('.cache');cache.mkdir(exist_ok=True)
    f=cache/hashlib.sha256(url.encode()).hexdigest()
    if not f.exists():
        data=subprocess.check_output(['curl','--fail','-LsS','--max-time','120','--retry','3',url])
        if len(data)<10: raise ValueError('Empty response at '+url)
        f.write_bytes(data)
    return f.read_bytes()
def summarise(input_label,pulled,reasons,rows,cols,source,method,scope,sort,actions,headline,summary,extra=''):
    assert len(rows)>=10 and len(actions)==3 and len(rows)==len(set(r[0] for r in rows))
    assert all(len(r)==len(cols) and all(str(v).strip() for v in r) for r in rows)
    assert pulled==sum(reasons.values())+len(rows),(pulled,dict(reasons),len(rows))
    dest=Path('.')
    with open('data.csv','w',encoding='utf-8',newline='') as f:
        writer=csv.writer(f);writer.writerow(cols);writer.writerows(rows)
    sample=random.Random(161226).sample(list(enumerate(rows,1)),10)
    report=[input_label+' pulled: '+str(pulled),'Ranked rows kept: '+str(len(rows)),'Removed or consolidated (first applicable reason):']+['  '+k+': '+str(v) for k,v in reasons.items()]
    report+=['',extra,'Ranking: '+sort,'Method: '+method,'Limits: '+scope,'','10 random ranked rows, without replacement. Python seed 161226.','Rank | '+' | '.join(cols)]
    report.extend(' | '.join(map(str,[i]+list(r))) for i,r in sample)
    report+=['','Sources']+[a+' '+b for a,b in source]
    Path('quality-report.txt').write_text('\n'.join(report)+'\n')
    print('\n'.join(report[:3]),headline,summary,sep='\n')
    Path('analysis.json').write_text(json.dumps(dict(label=input_label,pulled=pulled,reasons=reasons,cols=cols,source=source,method=method,scope=scope,sort=sort,actions=actions,headline=headline,summary=summary,extra=extra,sample=sample),ensure_ascii=False))
import openpyxl
urls=['https://www.england.nhs.uk/statistics/wp-content/uploads/sites/2/2026/'+a+'/Community-health-services-waiting-lists-2026-27-'+b+'.xlsx' for a,b in zip(['10','11','12'],['August','September','October'])]
g=collections.defaultdict(dict);n=0;c=collections.Counter()
for i,u in enumerate(urls):
    b=openpyxl.load_workbook(io.BytesIO(get(u)),read_only=True,data_only=True)
    z={}
    for tab in ['','a','b','c','d','e','f','g','h']:
        sh=b['Table 4'+tab]
        rows=sh.iter_rows(min_row=5,values_only=True);idx=next(rows).index('(A) Musculoskeletal service')
        for r in rows:
            if r[0]=='ICB' and r[1]:
                assert tab not in z.setdefault(r[1],{})
                z[r[1]][tab]=r[idx];z[r[1]]['name']=r[2]
    for k,v in z.items():
        n+=1
        if not all(type(v.get(j)) in (int,float) for j in ['']+list('abcdefgh')) or v['']<=0:c['Missing or zero total or incomplete bands']+=1;continue
        if sum(v[t] for t in 'abcdefgh')!=v['']:c['Bands do not reconcile']+=1;continue
        g[k][i]=(v['name'],sum(v[t] for t in 'fgh'),v[''])
out=[]
for k,d in g.items():
    if len(d)!=3:c['Incomplete quarter']+=len(d);continue
    c['Other two months combined into area']+=2
    v=[d[i][1] for i in range(3)]
    out.append([k,d[2][0].title().replace(' And ',' and ').replace(' Of ',' of '),min(v),*v,d[2][2],round(v[2]*100/d[2][2],1)])
out.sort(key=lambda x:(-x[2],-x[5],x[0]))
cnt=sum(v[2]>=1000 for v in out)
summarise('Integrated care board months',n,c,out,['ICB code','Area','Lowest count','August','September','October','October list','October share %'],list(zip(['August 2026','September 2026','October 2026'],urls))+[('NHS England · releases','https://www.england.nhs.uk/statistics/statistical-work-areas/community-health-services-waiting-lists/')],'Use NHS England community waiting lists for adult musculoskeletal services. Add the three bands from 127 days onwards (tables 4f–h). Require all eight bands to sum to the total in table 4 in each month and exclude incomplete areas. A thousand waits is a descriptive threshold.','These counts include many conditions besides back pain. The same wait can appear in several months. Do not add the monthly figures or infer eligibility, previously commissioned services or waits a new service would remove.','Highest three-month minimum first, then October count and area code. This rewards persistence across months.',[f'{r[1]} — {r[2]:,} or more long waits each month. {q}' for r,q in zip(out,['Ask what share of the list concerns lower back pain.','Check which community providers report the longest waits.','Check existing digital routes and exclusions with the local team.'])],f'{cnt} areas reported at least 1,000 long musculoskeletal waits in each of three months',f'{len(out)} areas had complete adult community figures from August to October 2026. In {out[0][1]}, the count above 18 weeks never fell below {out[0][2]:,}. {out[1][1]} and {out[2][1]} came next on the same measure. The figures show where to ask for a separate count of back pain referrals.')
