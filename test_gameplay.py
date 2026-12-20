from playwright.sync_api import sync_playwright
from pathlib import Path
p=Path('/mnt/data/dl_next/Dungeon_Legends/index.html')
errs=[]
with sync_playwright() as pw:
 b=pw.chromium.launch(headless=True,executable_path='/usr/bin/chromium',args=['--no-sandbox'])
 page=b.new_page(viewport={'width':390,'height':844})
 page.on('pageerror',lambda e:errs.append(str(e)))
 page.set_content('<script>Object.defineProperty(window,"localStorage",{value:{getItem:()=>null,setItem:()=>{},removeItem:()=>{}}});</script>'+p.read_text(),wait_until='domcontentloaded')
 # all main views render without errors
 for v in ['home','battle','cards','rewards','shop','frostfall','operators','profile','training','merchant','base']:
  page.evaluate(f"showView('{v}')")
  page.wait_for_timeout(60)
 # test custom chest artwork
 page.evaluate("showView('rewards')")
 assert page.locator('#chestlist .customChestIcon').count()==3
 # event calendar collapsed by default and all 21 days present when opened
 page.evaluate("showView('frostfall')")
 assert page.locator('.ffday').count()==21
 assert page.locator('#ffCalendar').evaluate('(e)=>!e.open')
 # matchmaking starts actual battle
 page.locator('.ffDragonMatch button').click();page.wait_for_timeout(1400)
 assert page.locator('#arena').is_visible()
 assert page.locator('.frostBossUnit').count()==1
 assert page.locator('#hand .card').count()>=2
 # deploy one troop, reposition near dragon for short test and force snowball
 page.locator('#hand .card').first.click()
 page.locator('#crArena').click(position={'x':100,'y':450})
 page.wait_for_timeout(250)
 page.evaluate("fight.units.find(u=>u.team==='player').y=13;fight.units.find(u=>u.team==='player').x=50;positionUnit(fight.units.find(u=>u.team==='player'));fight.bossShot=0")
 hp_before=page.evaluate("fight.units.find(u=>u.isBoss).hp")
 page.evaluate('tickBattle()')
 assert page.locator('.frostSnowball').count()==1
 hp_after=page.evaluate("fight.units.find(u=>u.isBoss).hp")
 assert hp_after<hp_before,(hp_before,hp_after)
 # end match and return to event
 page.evaluate("finishBattle(false)")
 page.wait_for_timeout(500)
 page.evaluate("closeModal();retreatBattle()")
 assert page.locator('#arena').is_hidden()
 # standard battle remains functional
 page.evaluate("showView('battle')")
 page.locator('#battleSetup .btn').click();page.wait_for_timeout(250)
 assert page.locator('#arena').is_visible()
 page.evaluate('retreatBattle()')
 b.close()
print('GAMEPLAY PASS; errors:',errs)
if errs: raise SystemExit(1)
