"""Playwright test, run from repo root. Only loopback requests are allowed."""
import os
from contextlib import contextmanager
from http.server import ThreadingHTTPServer, SimpleHTTPRequestHandler
from threading import Thread
from playwright.sync_api import sync_playwright

class Quiet(SimpleHTTPRequestHandler):
    def copyfile(self,src,dst):
        try:
            super().copyfile(src,dst)
        except (BrokenPipeError, ConnectionResetError):
            # Navigation cancels lazy media responses.
            pass

    def log_message(self,*args):
        pass

@contextmanager
def browser(width=390, height=844, reduced=False):
    server=ThreadingHTTPServer(('127.0.0.1',0), Quiet)
    Thread(target=server.serve_forever,daemon=True).start()
    addr='http://127.0.0.1:%s/'%server.server_port
    with sync_playwright() as pw:
        br=pw.chromium.launch(executable_path=os.getenv('CHROMIUM'), args=['--mute-audio'])
        ctx=br.new_context(viewport={'width':width,'height':height},has_touch=True,
                            reduced_motion='reduce' if reduced else 'no-preference')
        ctx.route('**/*',lambda r:r.continue_() if r.request.url.startswith(addr) else r.abort())
        p=ctx.new_page()
        p.set_default_timeout(4300)
        errors=[]
        p.on('pageerror',lambda error:errors.append(str(error)))
        try:
            yield p,addr
            assert not errors, errors
        finally:
            br.close()
            server.shutdown()

def stroke(p, name):
    r=p.locator(name).bounding_box()
    p.mouse.move(r['x']+.25*r['width'],r['y']+.25*r['height'])
    p.mouse.down()
    p.mouse.move(r['x']+.60*r['width'],r['y']+.72*r['height'],steps=16)
    p.mouse.up()

def play(p, game):
    tap=p.tap
    if game in ['writing','drawing']:
        if game=='writing':
            tap('#en')
            assert p.locator('#word').inner_text().isascii()
            tap('#ko')
        tap('#pad')
        tap('#done')
        assert not p.evaluate("id=>Garden.read(id)",game)
        stroke(p,'#pad')
        tap('#done')
        if game=='writing':
            p.wait_for_selector('#result.show')
            assert p.locator('#myWriting').is_visible()
            tap('#tryAgain')
            stroke(p,'#pad')
            tap('#done')
            tap('#next')
        else:
            tap('#drawNext',timeout=7000)
    if game=='number':
        count=p.locator('.number-item').count()
        assert 1<=count<=5
        wrong=p.locator('#numberChoices button').evaluate_all('(xs,n)=>xs.findIndex(x=>Number(x.textContent)!==n)',count)
        p.locator('#numberChoices button').nth(wrong).tap()
        assert not p.locator('#numberWin').is_visible()
        for item in p.locator('.number-item').all():
            item.tap()
        assert p.locator('#numberPrompt').inner_text()==str(count)+'개'
        p.get_by_role('button',name=str(count),exact=True).tap()
        tap('#numberNext')
    if game=='rabbit':
        for _ in range(3):
            tap('.rabbit-hole.up')
        tap('#rabbitContinue')
    if game=='cooking':
        tap('#cookingBegin')
        for food in ['🍓','🍇','🍌']:
            tap('[data-ingredient="'+food+'"]')
        tap('#cookingCookBtn')
        tap('#cookingAgain')
    if game=='memory':
        positions=p.locator('.memory-card img').evaluate_all('xs=>xs.map(x=>x.src)')
        assert len(positions)==4
        tap('#memoryStart')
        for key in set(positions):
            for i,src in enumerate(positions):
                if src==key:
                    tap('[data-card="%s"]'%i)
        tap('#memoryNext')
        assert p.locator('.memory-card').count()==6
    if game=='poop':
        p.wait_for_function('!poopEnded',timeout=7000)
        n=p.evaluate('[...poopDirty][0]')
        tap('[data-toilet="%s"]'%((n+1)%3))
        assert not p.locator('#poopResult').is_visible()
        tap('[data-toilet="%s"]'%n)
        tap('#poopNext')
        for step in range(3):tap(f'[data-wash="{step}"]')
    if game=='brush':
        tap('#brushPaste')
        for _ in range(2):
            p.locator('.brush-tooth.rotten').first.tap()
            p.locator('.brush-tooth.foamy').first.tap()
        tap('#brushContinue')
        assert not p.locator('#brushResult').is_visible()
    if game=='spot':
        tap('#spotHintButton')
        for diff in p.evaluate('spotCurrentDiffs()'):
            r=p.locator('#spotLeft .spot-photo-wrap').bounding_box()
            p.touchscreen.tap(r['x']+r['width']*diff['x']/100,r['y']+r['height']*diff['y']/100)
        tap('#spotCelebrateNext')
    if game=='tree':
        for tool in ['[data-seed="0"]','[data-tool="0"]','[data-tool="1"]','[data-tool="2"]']:
            tap(tool)
            tap('[data-plot="0"]')
        tap('#nextBtn')
        assert p.locator('[data-plot]').count()==2
    if game=='animals':
        tap('[data-food="🥕"]')
        b=p.locator('.animal.target').bounding_box()
        p.touchscreen.tap(b['x']+b['width']/2,b['y']+b['height']/2)
        tap('#next')
    if game=='story':
        tap('[data-pick="사과"]')
        tap('#send')
    if game=='echo':
        tap('#pads [data-key=a]')
        tap('#pads [data-key=b]')
        tap('#send')
        p.wait_for_function("Garden.read('echo.done.1')==='yes'")
    if game=='pattern':
        tap('#repeat')
        p.get_by_role('button',name='사과',exact=True).tap()
        assert not p.locator('#depart').is_visible()
        p.get_by_role('button',name='포도',exact=True).tap()
        tap('#depart')
        p.wait_for_function("document.getElementById('round').textContent==='2번째 역'")
        assert p.locator('.wagon').count()==6
    if game=='car':
        p.wait_for_timeout(300)
        assert p.locator('#field.ready').count()==1
        tap('#road')
        for _ in range(160):
            if p.locator('#win').is_visible():
                break
            if p.locator('#field.ready').count():
                tap('#road')
            p.wait_for_timeout(180)
        tap('#next')
    assert p.evaluate("id=>Garden.read(id)===Garden.day()",game)

def all_games():
    with browser() as (p,addr):
        p.goto(addr)
        p.tap('#sound')
        games=p.locator('.toy').evaluate_all('xs=>xs.map(x=>x.dataset.id)')
        assert len(set(games))==len(games)>=13
        for game in games:
            p.tap('[data-id="%s"]'%game)
            p.wait_for_selector('.garden-start')
            p.wait_for_function("document.querySelector('.garden-figure img').naturalWidth>0")
            p.tap('.garden-start')
            play(p,game)
            p.tap('#soeunHomeButton, .home')
            p.wait_for_selector('.toy')
            print('PASS',game,flush=True)
        p.tap('#book')
        assert p.locator('.album .won').count()==len(games)
        p.tap('#close')
        p.tap('#parent')
        p.tap('[data-level="challenge"]')
        p.tap('#close')
        p.tap('[data-id="memory"]')
        p.tap('.garden-start')
        assert p.locator('.memory-card').count()==6
        print('PASS collection and level',flush=True)

def dimensions():
    with browser(reduced=True) as (p,addr):
        p.goto(addr)
        games=p.locator('.toy').evaluate_all('xs=>xs.map(x=>x.href)')
        for w,h in [(320,568),(568,320),(768,1024),(1280,720)]:
            p.set_viewport_size({'width':w,'height':h})
            p.goto(addr)
            assert p.evaluate('document.documentElement.scrollWidth<=innerWidth')
            assert 'motion' not in p.locator('#friends img').evaluate('el=>el.currentSrc')
            for link in games:
                p.goto(link)
                start=p.locator('.garden-start')
                start.wait_for()
                box=start.bounding_box()
                assert box['y']+box['height']<=h+1, (w,link,box)
                start.tap()
                home=p.locator('#soeunHomeButton,.home')
                home.wait_for()
                box=home.bounding_box()
                assert box['x']>=0 and box['y']>=0 and box['x']+box['width']<=w+1, (link,box)
                assert p.evaluate('document.documentElement.scrollWidth<=innerWidth+1'), (w,link)
            print('PASS',w,h,flush=True)


def edges():
    with browser(568,320) as (p,addr):
        p.goto(addr)
        p.tap('#parent')
        p.tap('[data-level="challenge"]')
        p.tap('#close')
        p.tap('#sound')
        p.tap('[data-id="writing"]')
        p.tap('.garden-start')
        stroke(p,'#pad')
        p.tap('#done')
        p.wait_for_selector('#result.show')
        assert p.locator('#myWriting').is_visible()
        assert p.locator('#points').inner_text()==p.locator('#word').inner_text()
        r=p.locator('#next').bounding_box()
        assert r['y']+r['height']<=320
        p.goto(addr+'play.html?game=number')
        p.tap('.garden-start')
        stroke(p,'#numberCanvas')
        p.tap('#numberCheck')
        p.wait_for_function("!numberBusy")
        count=p.locator('.number-item').count()
        p.get_by_role('button',name=str(count),exact=True).tap()
        p.wait_for_selector('#numberWin.show')
        p.goto(addr+'play.html?game=rabbit')
        p.tap('.garden-start')
        assert p.locator('#rabbitTime').inner_text()=='20초'
        assert '꺼짐' in p.locator('#rabbitSoundToggle').inner_text()
        print('PASS challenge, blocked OCR, sound',flush=True)
        p.goto(addr+'play.html?game=poop')
        p.tap('.garden-start')
        p.wait_for_timeout(450)
        p.set_viewport_size({'width':390,'height':844})
        p.wait_for_selector('.poop-kid.doing')
        p.wait_for_timeout(100)
        actor=p.locator('.poop-kid').bounding_box()
        seat=p.locator('.visited').bounding_box()
        assert abs(actor['x']+actor['width']/2-seat['x']-seat['width']/2)<5
        assert actor['y']<seat['y']+seat['height'] and actor['y']+actor['height']>seat['y']
        print('PASS portrait rotation during visitor',flush=True)
        p.set_viewport_size({'width':320,'height':568})
        p.goto(addr+'animals.html')
        p.tap('.garden-start')
        for food in p.locator('.food').all():
            r=food.bounding_box()
            assert r['y']+r['height']<=568
        p.goto(addr+'tree.html')
        p.tap('.garden-start')
        p.drag_and_drop('[data-seed="0"]','[data-plot="0"]')
        assert p.locator('[data-seed="0"]').is_disabled()
        p.goto(addr+'play.html?game=cooking')
        p.tap('.garden-start')
        p.tap('#cookingBegin')
        p.drag_and_drop('[data-ingredient="🍓"]','#cookingDish')
        assert p.locator('[data-ingredient="🍓"]').is_disabled()
        print('PASS food visibility, tree and cooking drag',flush=True)

def advanced():
    with browser(568,320) as (p,addr):
        p.goto(addr)
        p.evaluate("Garden.save('level','challenge')")
        # Prepare a late stage. Check the actual hit areas, including the last row.
        for game,prepare,selector,n in [
            ('memory','memoryStage=12;memoryMakeDeck()','.memory-card',24),
            ('cooking','cookingStage=6;cookingPickRecipe();cookingBegin()','.cooking-option',7)
        ]:
            p.goto(addr+'play.html?game='+game)
            p.tap('.garden-start')
            p.evaluate(prepare)
            p.wait_for_timeout(250)
            cards=p.locator(selector)
            assert cards.count()==n
            for card in cards.all():
                assert card.evaluate("""el=>{
                  const b=el.getBoundingClientRect();
                  const x=b.left+b.width/2;
                  return b.height>=36 && [b.top+8,b.bottom-8].every(y=>el.contains(document.elementFromPoint(x,y)))
                }"""),(game,card.bounding_box())
        print('PASS challenge 24 cards and 7 ingredients',flush=True)
        p.goto(addr+'play.html?game=number')
        p.tap('.garden-start')
        count=p.locator('.number-item').count()
        p.get_by_role('button',name=str(count),exact=True).tap()
        p.tap('#gardenLeave')
        p.wait_for_selector('.toy')
        assert p.locator('#count').inner_text()=='1'
        p.evaluate("() => {Storage.prototype.setItem=()=>{throw new Error('full')}}")
        p.tap('#parent')
        p.tap('[data-level="easy"]')
        assert p.locator('[data-level="easy"]').get_attribute('aria-pressed')=='true'
        print('PASS direct exit, write failure fallback',flush=True)


if __name__=='__main__':
    advanced()
    edges()
    all_games()
    dimensions()
