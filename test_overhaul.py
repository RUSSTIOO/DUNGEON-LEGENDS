from playwright.sync_api import sync_playwright
from pathlib import Path
p=Path('/mnt/data/dl_next/Dungeon_Legends/index.html')
errs=[]
with sync_playwright() as pw:
 b=pw.chromium.launch(headless=True,executable_path='/usr/bin/chromium',args=['--no-sandbox'])
 for width,height in [(390,844),(768,1024),(1440,900)]:
  page=b.new_page(viewport={'width':width,'height':height})
  page.on('pageerror',lambda e:errs.append(str(e)+' STACK '+getattr(e,'stack','')))
  page.on('console',lambda m: errs.append('console:'+m.text) if m.type=='error' else None)
  page.set_content('<script>Object.defineProperty(window,\"localStorage\",{value:{getItem:()=>null,setItem:()=>{},removeItem:()=>{}}});</script>'+p.read_text(),wait_until='domcontentloaded')
  page.wait_for_timeout(400)
  # event button is direct event link
  page.locator('#moreNavBtn').click();page.wait_for_timeout(100)
  print('DEBUG',width,'errs',errs,'frost root',page.locator('#frostfallRoot').inner_text()[:200] if page.locator('#frostfallRoot').count() else 'missing','views',page.locator('.view.active').get_attribute('id')); assert page.locator('#frostfallRoot .ffDragonMatch').count()==1
  assert page.locator('#ffCalendar').count()==1
  assert page.locator('#ffCalendar').evaluate('(e)=>!e.open')
  page.locator('#ffCalendar summary').click();assert page.locator('#ffCalendar').evaluate('(e)=>e.open')
  assert page.locator('.ffday').count()==21
  assert page.locator('.ffday .customChestIcon').count()==0
  # Chest vault custom SVGs
  page.locator('#bottomNav button[data-view="rewards"]').click();page.wait_for_timeout(100)
  assert page.locator('#chestlist .customChestIcon').count()==3
  # ensure no horizontal overflow
  dims=page.evaluate('({sw:document.documentElement.scrollWidth,cw:document.documentElement.clientWidth})')
  assert dims['sw']<=dims['cw']+1,(width,dims)
  if width==390:
   page.locator('#bottomNav button[data-view="frostfall"]').click()
   page.locator('.ffDragonMatch button').click();page.wait_for_timeout(1500)
   assert page.locator('#arena').is_visible()
   assert page.locator('.frostBossUnit').count()==1
   # select first troop and deploy
   first=page.locator('#hand .card').first
   first.click();page.locator('#crArena').click(position={'x':150,'y':450});page.wait_for_timeout(6000)
   # boss still in arena and snowball logic has had time to fire
   assert page.locator('.frostBossUnit').count()==1
   assert page.locator('#battleHint').inner_text()!=''
   page.locator('#arena .btn.blue').click();page.wait_for_timeout(200)
   assert page.locator('#arena').is_hidden()
  print('PASS',width,dims)
  page.close()
 b.close()
print('errors',errs)
if errs: raise SystemExit(1)
