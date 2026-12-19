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
    t.goto((root/'meeting.html').as_uri())
    print(errors)
    assert t.locator('.node').count()==4
    t.locator('.node').nth(2).click()
    t.locator('#n2 article button').first.click()
    assert t.locator('dialog .hit').count()
    t.keyboard.press('Escape')
    t.get_by_text('分区处理',exact=True).click()
    assert t.locator('[data-k=qty2]').input_value()=='2'
    t.locator('[data-k=model2]').fill('Example X')
    t.locator('details summary').first.click()
    for i,x in enumerate([2,5,10,10,5,0,80]):
        t.locator(f'[data-k=cap{i}]').fill(str(x))
    assert '85.00' in t.locator('output').inner_text()
    with t.expect_download() as a:t.get_by_text('导出进度 JSON').click()
    with t.expect_download() as f:t.get_by_text('保存可编辑会议版 HTML').click()
    import tempfile
    with tempfile.TemporaryDirectory() as folder:
        session=Path(folder)/'session.html'
        f.value.save_as(session)
        t.goto(session.as_uri())
    assert t.locator('[data-k=model2]').input_value()=='Example X'
    t.goto((root/'desk.html').as_uri())
    t.locator('input[type=file]').set_input_files(a.value.path())
    t.get_by_text('选型会',exact=True).click()
    assert t.locator('[data-k=model2]').input_value()=='Example X'
    t.goto((root/'reader.html').as_uri()+'#R4')
    assert t.locator('.hit').count()==1
    assert '七天' in t.locator('mark').inner_text()
    assert not errors,errors
    b.close()
    print('OK')


