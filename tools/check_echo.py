"""Tap the moonlight ensemble and verify the new ordered hints."""
from check_garden import browser
from check_studios import hit

def fill(p,keys):
    for k in keys:
        p.tap(f'#pads [data-key="{k}"]')

def edit(p):
    p.wait_for_selector('#pads button:enabled',timeout=6500)

def free_play():
    with browser(320,568,reduced=True) as (p,a):
        p.goto(a)
        p.tap('#sound')
        p.tap('#concert a:last-child')
        assert '곡을 만들어' in p.inner_text('.garden-guide p')
        p.tap('.garden-start')
        fill(p,'aazb')
        p.tap('#pieces button:last-child')
        assert p.evaluate("Garden.read('echo.song')==='aazb'")
        p.tap('#send')
        edit(p)
        assert p.evaluate("!Garden.read('echo') && musicTrack.paused")
        p.tap('.home')
        p.tap('#concert a:last-child')
        p.tap('.garden-start')
        assert p.locator('#notes [data-key]').count()==4
        p.tap('#undo')
        assert p.evaluate("Garden.read('echo.song')==='aaz'")
        p.tap('#listen')
        assert not p.evaluate("Garden.read('echo.song')")
        print('PASS compose, mute, playback, return, undo and clear',flush=True)
        fill(p,'azzbaabb')
        p.reload()
        p.tap('.garden-start')
        assert '지워' in p.inner_text('#prompt')
        assert p.locator('#pads button:enabled').count()==0
        p.tap('#undo')
        edit(p)
        print('PASS full score restored and edited',flush=True)
        p.tap('#pieces button:nth-child(5)')
        p.tap('.garden-help')
        assert '쿵은 톡' in p.inner_text('.garden-caption')
        print('PASS changing rules in help',flush=True)

def concert():
    with browser(568,320) as (p,a):
        p.goto(a)
        p.tap('#concert a:first-child')
        p.tap('.garden-start')
        for n,keys in enumerate(['ab','azb','bbza','azba','baz','azba'],1):
            edit(p)
            assert p.inner_text('#pieces [aria-current=true]')==str(n)
            hit(p,'#pieces button,#pads button,footer button')
            assert not p.locator('#notes [data-key]').count()
            if n==3:
                for _ in range(2):
                    fill(p,'aaaa')
                    p.tap('#send')
                    edit(p)
                    assert not p.evaluate("EchoPath.done(3)")
                assert '톡' in p.inner_text('#prompt')
                p.tap('#listen')
                edit(p)
            if n==5:
                p.tap('.home')
                p.wait_for_selector('#concert')
                assert p.get_attribute('#concert a:first-child','href').endswith('step=5')
                p.tap('#concert a:first-child')
                assert '바꿔' in p.inner_text('.garden-guide p') or '쿵은 톡' in p.inner_text('.garden-guide p')
                p.tap('.garden-start')
                edit(p)
            fill(p,keys)
            p.tap('#send')
            p.wait_for_function(f'EchoPath.done({n})',timeout=6000)
            assert p.evaluate('EchoPath.count()')==n
            if n==1:
                p.tap('#listen')
                edit(p)
                fill(p,'ab')
                p.tap('#send')
                p.wait_for_function("document.getElementById('send').textContent.includes('다음')")
                assert '연속 성공' in p.inner_text('#prompt') and p.evaluate('EchoPath.count()')==1
                print('PASS replay without duplicate credit',flush=True)
            print('PASS listen and respond',n,flush=True)
            p.tap('#send')
        assert 'step=free' in p.url
        p.tap('.home')
        p.tap('#parent')
        assert '달빛 악단 · 6 / 6' in p.inner_text('#contents')
        print('PASS family log after concert',flush=True)

def pairs():
    with browser(320,568) as (p,a):
        for n in (4,5,6):
            p.goto(a+'play.html?game=cooking&step='+str(n))
            p.tap('.garden-start')
            p.tap('#cookingBegin')
            recipe=p.evaluate('cookingRecipe.ingredients')
            for i,(key,name) in enumerate(recipe):
                p.tap('#cookingSub')
                text=p.inner_text('#cookingInstruction')
                assert all(x[1] in text for x in recipe[i:i+2])
                assert not any(x[1] in text for x in recipe[i+2:])
                hit(p,'#cookingSub,[data-ingredient]:enabled')
                p.tap('[data-ingredient="'+key+'"]')
            p.tap('#cookingCookBtn')
            p.tap('#cookingAgain')
            print('PASS paired cooking hints and completion',n,flush=True)

if __name__=='__main__':
    free_play()
    pairs()
    concert()
