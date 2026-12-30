"""Local tender studio. Python 3.10+. Never sends source files anywhere."""
from pathlib import Path
import sys,json,shutil,html,math
import pymupdf as pdf
from openpyxl import Workbook
from openpyxl.styles import Font,PatternFill,Alignment
from openpyxl.utils import get_column_letter

def save(p,d):
    with p.open('x',encoding='utf8') as f:json.dump(d,f,ensure_ascii=False,indent=2)

def extract(src,out):
    out.mkdir(parents=True)
    pages=[]
    with pdf.open(src) as doc:
        for i,page in enumerate(doc,1):
            t=page.get_text(sort=True)
            page.get_pixmap(matrix=pdf.Matrix(1.6,1.6)).save(str(out/f'{i}.jpg'))
            pages.append(dict(text=t,zh='',check='视觉核查' if len(t.strip())<60 else '待校对'))
    save(out/'input.json',dict(title=src.stem,source=str(src.resolve()),pages=pages,items=[],nodes=[],checks=[],questions=[]))

def demo(out):
    out.mkdir(parents=True)
    doc=pdf.open()
    d=dict(title='城市档案服务 · 虚构演练',source='sample.pdf',pages=[],items=[],nodes=[],checks=[],questions=['备用链路是否必须物理隔离？ / Must backup links be physically isolated?'],deadline='未提供',scope='一套服务及配套设施')
    for i,(en,zh,name,owner,task) in enumerate([
      ('Provide two intake stations.','提供两个接收站。','资料接收','实施组','提交站点布置图'),
      ('Support both PDF and CSV.','同时支持 PDF 和 CSV。','格式处理','技术组','提供两种格式的验证记录'),
      ('Usable storage shall be at least 80 TB.','净可用容量至少 80 TB。','数据归档','采购组','索取容量计算书'),
      ('Assistance sept jours sur sept.','每周七天提供支持。','运行保障','服务组','提供书面服务范围')],1):
        page=doc.new_page()
        page.insert_text((48,70),'CIVIC ARCHIVE   /   FICTIONAL RFP',fontsize=18)
        page.insert_text((48,145),f'{i}.1   '+en,fontsize=14)
        d['pages'].append(dict(text=f'{i}.1   '+en,zh=f'{i}.1   '+zh,check='示例'))
        d['items'].append(dict(id=f'R{i}',clause=f'{i}.1',page=i,kind='强制',en=en,zh=zh,owner=owner,task=task,tid=f'T{i}',params=[dict(id=f'P{i}-{k}',need=x) for k,x in enumerate(['PDF','CSV'] if i==2 else [zh],1)]))
        d['nodes'].append(dict(name=name,icon=['intake','process','storage','service'][i-1],refs=[f'R{i}'],detail=zh,qty=2 if i==1 else 1,after=[i-2] if i>1 else []))
    d['plans']=[dict(name='集中处理',qty={'1':1,'2':1}),dict(name='分区处理',qty={'1':2,'2':2})]
    d['checks']=[dict(name=x,owner=y) for x,y in [('核授权及签署主体','商务组'),('核报价与技术文件隔离','商务组'),('复查截止时间及递交方式','负责人')]]
    doc.save(out/'sample.pdf')
    save(out/'input.json',d)
    build(out/'input.json',out/'kit')

def build(src,out):
    d=json.loads(src.read_text(encoding='utf-8-sig'))
    import re
    root=src.parent
    for n in d['nodes']:
        if any(type(j)!=int or not 0<=j<len(d['nodes']) for j in n.get('after',[])):raise ValueError(n)
    for plan in d.get('plans',[]):
        if any(not j.isdigit() or int(j)>=len(d['nodes']) for j in plan['qty']):raise ValueError(plan)
    for r in d['items']:
        if not re.fullmatch('[A-Za-z0-9_-]+',r['id']):raise ValueError(r['id'])
        if r.get('boxes') and any(len(b)!=4 or not all(isinstance(x,(float,int)) and 0<=x<=1 for x in b) for b in r['boxes']):raise ValueError('boxes')

    doc=pdf.open(root/d['source'])
    pages=d['pages']
    items=d['items']
    if len(doc)!=len(pages) or not items:raise ValueError('核对页数及条款')
    ids=set()
    for r in items:
        if not 1<=r['page']<=len(doc):raise ValueError(r['id'])
        for a in [r,*r['params']]:
            if not a['id'] or a['id'] in ids:raise ValueError(a['id'])
            ids.add(a['id'])
        p=doc[r['page']-1]
        if not r.get('boxes'):
            r['boxes']=[]
            for b in p.search_for(r['en']) if r['en'].strip() else []:
                b=b*p.rotation_matrix
                r['boxes'].append([b.x0/p.rect.width,b.y0/p.rect.height,b.width/p.rect.width,b.height/p.rect.height])
    for n in d['nodes']:
        if not set(n['refs']) <= {r['id'] for r in items}:raise ValueError(n)
    out.mkdir(parents=True)
    shutil.copyfile(root/d.pop('source'),out/'original.pdf')
    cn=pdf.open()
    for i,(p,a) in enumerate(zip(doc,pages),1):
        p.get_pixmap(matrix=pdf.Matrix(1.9,1.9)).save(str(out/f'p{i}.jpg'),jpg_quality=88)
        if not a['zh'].strip():a['zh']='【缺译，待补】'
        pg=cn.new_page(width=760,height=1050)
        pg.insert_text((35,36),f'WORKING TRANSLATION    /    {i}',fontsize=14)
        _,scale=pg.insert_htmlbox((35,50,725,1020),'<div>'+html.escape(a['zh']).replace('\n','<br>')+'</div>',css='div{font-size:15pt;line-height:1.45}')
        if scale<.68:print('检查译文密度',i)
    cn.save(out/'translation.pdf',garbage=4,deflate=True)
    for i,n in enumerate(d['nodes']):
        if n.get('image'):
            from PIL import Image
            im=Image.open(root/n['image'])
            im.thumbnail((900,600))
            n['image']=f'node{i}.png'
            im.save(out/n['image'])
    for r in items:
        if r.get('file'):
            f=root/r['file']
            if f.suffix.lower() not in ['.pdf','.jpg','.png','.docx','.xlsx']:raise ValueError(f)
            target='proof'+str(items.index(r))+f.suffix.lower()
            shutil.copyfile(f,out/target)
            r['file']=target
    d.setdefault('version',src.stem)
    workbook(d,out)
    template=(Path(__file__).resolve().parents[1]/'workbench'/'index.html').read_text(encoding='utf8')
    token='<script id="seed" type="application/json">null</script>'
    if template.count(token)!=1:raise ValueError('工作台模板标记异常')
    payload=json.dumps(d,ensure_ascii=False).replace('<',r'\u003c')
    (out/'desk.html').write_text(template.replace(token,token.replace('>null<','>'+payload+'<')),encoding='utf8')
    for mode in ['reader','meeting']:
        (out/(mode+'.html')).write_text('<!doctype html><meta charset="utf-8"><title>Tender Desk</title><a href="desk.html">打开投标工作台</a><script>location.replace("desk.html"+(location.hash||"#'+mode+'"))</script>',encoding='utf8')
    save(out/'project.json',d)
    print(out,len(items),'条款；未定位', [r['id'] for r in items if not r['boxes']])

def workbook(d,out):
    w=Workbook()
    w.remove(w.active)
    for k,(name,cols) in enumerate([
      ('分工与交付','任务ID 负责人 类别 要交什么 办理方式 现状 具体动作与缺口 中文页 原文页 历史原件 限制 条款 归口ID 协作 签发 期限 验收标准 复核 进度 回填'),
      ('中外技术偏离表','条款 标记 负责人 模块 中文要求 中文页 原文页 办理方式 初判 材料初核 原件 依据与待确认 证明状态 限制 外文原文 ID 任务ID 实供或拟答 偏离判定 影响 终版依据及页码'),
      ('参数集中核查','负责人 条款 模块 核查参数 要求及单位 实供值 判定 差距 中文页 原文页 原件 限制 父条款 证据及页码 参数ID')]):
        s=w.create_sheet(name)
        s.append(cols.split())
        s.freeze_panes='D2'
        for r in d['items']:
            g=lambda x:r.get(x,'')
            o,c,a,t,h,l=g('owner'),g('clause'),r['id'],r['tid'],g('history'),g('limit')
            m=' / '.join(n['name'] for n in d['nodes'] if a in n['refs'])
            rows=[[[t,o,g('category'),r['task'],g('method'),g('current'),g('gap'),'CN','SRC',h,l,c,a,g('assist'),g('issuer'),g('due'),g('accept'),g('review'),g('progress'),g('note')]],
                  [[c,g('kind'),o,m,r['zh'],'CN','SRC',g('method'),g('initial'),g('current'),h,g('gap'),g('proof'),l,r['en'],a,t,g('offer'),g('status') or '待核',g('impact'),g('evidence')]],
                  [[o,c,m,p.get('name',p['id']),p['need'],p.get('actual'),p.get('status','待核'),p.get('gap'),'CN','SRC',h,l,a,p.get('evidence'),p['id']] for p in r['params']]][k]
            for row in rows:
                s.append(row)
                for j,cell in enumerate(s[s.max_row],1):
                    v=cell.value
                    if isinstance(v,str):cell.data_type='s'
                    if cols.split()[j-1] in ('中文页','原文页'):
                        cell.value=str(r['page'])
                        cell.hyperlink=('translation.pdf#page='+str(r['page']) if v=='CN' else 'desk.html#'+a)
                    if cols.split()[j-1] in ('原件','历史原件') and g('file'):
                        cell.value=h or '查看'
                        cell.hyperlink=g('file')
                    cell.font=Font(name='Microsoft YaHei',size=10,color='007D84' if cell.hyperlink else '203450')
                    cell.fill=PatternFill('solid',fgColor='E9F5F4' if cell.row%2==0 else 'F6F8FB')
                    cell.alignment=Alignment(wrap_text=True,vertical='center')
                s.row_dimensions[s.max_row].height=min(405,max(48,16*math.ceil(max(map(lambda x:len(str(x)),row))/12)))
        for cell in s[1]:
            cell.fill=PatternFill('solid',fgColor='183650')
            cell.font=Font(color='FFFFFF',bold=True)
            s.column_dimensions[cell.column_letter].width=42 if cell.value in ['中文要求','外文原文','要交什么','要求及单位'] else 21
        s.auto_filter.ref=s.dimensions
        s.row_dimensions[1].height=26
    w.save(out/'team.xlsx')

if __name__=='__main__':
    {'extract':extract,'demo':demo,'build':build}[sys.argv[1]](*map(Path,sys.argv[2:]))

