from playwright.sync_api import sync_playwright
import subprocess,sys,time,tempfile,os,csv
from pathlib import Path
with tempfile.TemporaryDirectory() as tmp:
 p=subprocess.Popen([sys.executable,'-c',f'import server;from pathlib import Path;server.DB=Path({tmp!r})/"test.sqlite";server.ThreadingHTTPServer(("127.0.0.1",5000),server.Handler).serve_forever()'],stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL)
 try:
  time.sleep(2)
  with sync_playwright() as w:
   b=w.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox']); page=b.new_page(viewport={'width':1280,'height':900},accept_downloads=True);errors=[];page.on('pageerror',lambda e:errors.append(str(e)));page.goto('http://127.0.0.1:5000');page.locator('#run').click();page.wait_for_function("document.querySelector('#export').disabled === false",timeout=35000); print('PASS live browser solve:',page.locator('#metrics').inner_text());page.screenshot(path='desktop.png',full_page=True)
   with page.expect_download() as d: page.locator('#export').click()
   rows=list(csv.reader(open(d.value.path())));assert len(rows)==5 and len(rows[0])==7;print('PASS CSV download and parse')
   page.wait_for_function("document.querySelector('#student').options.length > 0");
   for i in range(20):
    page.locator('#student').select_option(str(i))
    if page.locator('#reserve').is_enabled():break
   page.locator('#reserve').click();page.wait_for_function("document.querySelector('#status').textContent.startsWith('Reserved')");assert 'Item #' in page.locator('#bookings').inner_text();print('PASS browser reservation');page.reload();page.wait_for_function("document.querySelector('#bookings').textContent.includes('Item #')");print('PASS persistence after reload');page.set_viewport_size({'width':390,'height':844});page.screenshot(path='mobile.png',full_page=True);assert page.evaluate('document.documentElement.scrollWidth <= innerWidth');assert not errors,errors;print('PASS mobile width and no JavaScript errors');b.close()
 finally:p.terminate();p.wait()
