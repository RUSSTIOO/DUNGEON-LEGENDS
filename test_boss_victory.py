from playwright.sync_api import sync_playwright
from pathlib import Path
p=Path('/mnt/data/dl_next/Dungeon_Legends/index.html')
with sync_playwright() as pw:
 b=pw.chromium.launch(headless=True,executable_path='/usr/bin/chromium',args=['--no-sandbox'])
 page=b.new_page(viewport={'width':390,'height':844})
 errors=[];page.on('pageerror',lambda e:errors.append(str(e)))
 page.set_content('<script>Object.defineProperty(window,"localStorage",{value:{getItem:()=>null,setItem:()=>{},removeItem:()=>{}}});</script>'+p.read_text())
 page.evaluate("showView('frostfall')")
 page.locator('.ffDragonMatch button').click();page.wait_for_timeout(1300)
 page.locator('#hand .card').first.click();page.locator('#crArena').click(position={'x':100,'y':450});page.wait_for_timeout(150)
 page.evaluate("let u=fight.units.find(u=>u.team==='player');u.x=50;u.y=13;u.hp=100;u.maxHp=100;positionUnit(u);fight.bossShot=0;fight.units.find(u=>u.isBoss).hp=1;state.eventBoss.hp=1")
 troop_before=page.evaluate("fight.units.find(u=>u.team==='player').hp")
 page.evaluate('tickBattle()')
 assert page.evaluate('state.eventBoss.defeated') is True
 assert page.evaluate('state.snowflakes')>=200
 assert page.evaluate("state.eventOwned.includes('glacierwyrm')") is True
 assert page.locator('#arenaResult').inner_text()=='DRAGON SLAIN!'
 print('BOSS VICTORY PASS; troop hp before snowball',troop_before,'errors',errors)
 assert not errors
 b.close()
