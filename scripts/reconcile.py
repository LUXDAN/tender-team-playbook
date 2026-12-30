"""Apply an exported meeting to the same ordered baseline, preserving the original."""
import sys,json
from pathlib import Path
from build import save
src,record,out=map(Path,sys.argv[1:])
d,a=[json.loads(p.read_text(encoding='utf-8-sig')) for p in (src,record)]
if out.parent.resolve()!=src.parent.resolve():raise ValueError('新版请与输入放在同一目录')
if a.get('format')=='TenderDesk/1':
    base=a.get('studio')
    if not base:raise ValueError('精简项目请先按条款 ID 对照原件补齐，再回填')
    if [r['id'] for r in a['items']]!=[r['id'] for r in base['items']]:raise ValueError('主表和条款不匹配')
    d['desk']={k:a[k] for k in ('files','lot','lang','zone','deadline','printed','stage','notes','volumes')}
    for row,r in zip(a['items'],d['items']):
        r['gap']=row.get('issue','')
        r['where']=row.get('where','')
        r['filed']=row.get('status')=='已入卷'
    a=dict(title=base['title'],version=base.get('version'),ids=[r['id'] for r in base['items']],state=base['session'])
if a.get('version')==src.stem and 'version' not in d:d['version']=src.stem
if (d['title'],d.get('version'),[r['id'] for r in d['items']])!=(a['title'],a.get('version'),a['ids']):raise ValueError('版本不匹配')
s=a['state']
def apply(x,m,i):
    for key,name in m.items():
        if key+i in s:x[name]=s[key+i]
for i,r in enumerate(d['items']):
    apply(r,dict(t='progress',s='status',file='evidence',offer='offer',memo='note',due='due'),str(i))
    for j,p in enumerate(r['params']):
        apply(p,dict(p='actual',b='evidence',ps='status'),f'{i}_{j}')
    if r.get('status')=='已核实' and (not r.get('evidence') or any(p.get('status')!='已核实' or not p.get('actual') or not p.get('evidence') for p in r['params'])):
        r['status']='待核'
        s['s'+str(i)]='待核'
        print('退回复核',r['id'])
for i,n in enumerate(d['nodes']):
    apply(n,dict(model='model',qty='qty',who='owner',op='issue'),str(i))
d['version']=out.stem
d['session']=s
save(out,d)
