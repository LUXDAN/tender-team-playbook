from pathlib import Path
import sys,json
from playwright.sync_api import sync_playwright
from openpyxl import load_workbook
import pymupdf as pdf
root=Path(sys.argv[1]).resolve()
assert [s.max_row for s in load_workbook(root/'team.xlsx')]==[5,5,6]
assert '接收站' in pdf.open(root/'translation.pdf')[0].get_text()
with sync_playwright() as p:
    b=p.chromium.launch(channel='msedge',headless=True)
    t=b.new_page()
    t.set_default_timeout(3500)
    errors=[]
    t.on('pageerror',lambda e:errors.append(str(e)))
    t.on('dialog',lambda d:d.accept())
    t.goto((root/'desk.html').as_uri()+'#meeting')
    print(errors)
    assert t.locator('.node').count()==4
    t.locator('.node').nth(2).click()
    t.locator('#n2 article button').first.click()
    assert t.locator('dialog .hit').count()
    t.keyboard.press('Escape')
    t.get_by_text('分区处理',exact=True).click()
    assert t.locator('[data-k=qty2]').input_value()=='2'
    t.locator('[data-k=model2]').fill('Example X')
    t.locator('#view details summary').first.click()
    for i,x in enumerate([2,5,10,10,5,0,80]):
        t.locator(f'[data-k=cap{i}]').fill(str(x))
    assert '85.00' in t.locator('output').inner_text()
    with t.expect_download() as a:t.get_by_text('导出进度',exact=True).click()
    with t.expect_download() as f:t.get_by_text('保存可编辑会议版 HTML').click()
    import tempfile
    with tempfile.TemporaryDirectory() as folder:
        session=Path(folder)/'session.html'
        f.value.save_as(session)
        t.goto(session.as_uri())
    assert t.locator('[data-k=model2]').input_value()=='Example X'
    t.goto((root/'desk.html').as_uri())
    t.locator('#load').set_input_files(a.value.path())
    t.get_by_text('图解选型会',exact=True).click()
    assert t.locator('[data-k=model2]').input_value()=='Example X'
    t.goto((root/'desk.html').as_uri()+'#R4')
    assert t.locator('.hit').count()==1
    assert '七天' in t.locator('mark').inner_text()
    assert not errors,errors
    import subprocess
    web=Path(__file__).resolve().parents[1]/'workbench'/'index.html'
    t.goto(web.as_uri())
    assert '$tender-team-playbook' in t.locator('#prompt').input_value()
    def click(x):t.get_by_text(x,exact=True).first.click()
    click('试用虚构案例')
    click('双语读标')
    assert 'Two readers' in t.locator('#view').inner_text()
    click('图解选型会')
    assert t.locator('.node').count()==2
    click('签章与换页')
    assert '5 / 6' in t.locator('#app').inner_text()
    click('退出演示')
    assert not t.locator('[name=title]').input_value()
    def load(data):
        t.locator('#load').set_input_files(dict(name='progress.json',mimeType='application/json',buffer=json.dumps(data).encode()))
        t.wait_for_function("document.querySelector('#toast').hidden || !document.querySelector('#toast').textContent.includes('导入失败')")
    load(dict(format='TenderDesk/1',title='Old',items=[],volumes=[],checks=[],files=[],stage='新标启动',printed='尚未打印'))
    t.locator('[name=title]').evaluate("el=>{if(el.value!=='Old') throw Error('legacy import')}")
    d=json.loads((root/'project.json').read_text(encoding='utf-8'))
    load(d)
    t.locator('#studio').wait_for()
    load(dict(title=d['title'],version=d['version'],ids=[r['id'] for r in d['items']],state={'model2':'Old Plan'}))
    click('图解选型会')
    assert t.locator('[data-k=model2]').input_value()=='Old Plan'
    for k,v in [('offer2','90 TB'),('file2','sheet p.3'),('p2_0','90 TB'),('b2_0','sheet p.3')]:
        t.locator('[data-k='+k+']').fill(v)
    for k in ['ps2_0','s2']:t.locator('[data-k='+k+']').select_option(label='已核实')
    click('分工与证据')
    assert '已核实' in t.locator('#table').inner_text()
    click('图解选型会')
    click('分区处理')
    assert t.locator('[data-k=s2]').input_value()=='待核'
    click('复核与交接')
    t.locator('[data-gate="0"]').check()
    click('参数与纪要')
    click('澄清与纪要')
    t.locator('[data-k=summary]').fill('Test minutes')
    click('复核与交接')
    assert not t.locator('[data-gate="0"]').is_checked()
    with t.expect_download() as result:t.locator('#save').click()
    with tempfile.TemporaryDirectory() as folder:
        base=Path(folder)/'input.json'
        base.write_bytes((root.parent/'input.json').read_bytes())
        v2=base.with_name('v2.json')
        subprocess.run([sys.executable,str(web.parents[1]/'scripts'/'reconcile.py'),str(base),str(result.value.path()),str(v2)],check=True)
        new=json.loads(v2.read_text(encoding='utf-8'))
        assert new['session']['summary']=='Test minutes' and new['items'][2]['status']=='待核'
    t.set_viewport_size({'width':390,'height':840})
    for name in ['启动项目','分工与证据','双语读标','图解选型会','参数与纪要','签章与换页','复核与交接']:
        click(name)
        assert t.evaluate('document.documentElement.scrollWidth<=innerWidth+2'),name
    assert not errors,errors
    b.close()
    print('OK')


