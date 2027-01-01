"""Story mailbox touches, role reversal, correction and return paths."""
from check_garden import browser
from check_studios import hit

def choose(p, *words):
    for word in words:
        p.tap('[data-pick="%s"]' % word)

def send(p):
    p.tap('#send')
    assert p.inner_text('#listen')=='내 이야기'

def next_letter(p):
    p.wait_for_timeout(500)
    p.tap('#send')

def letters():
    with browser(320,568,reduced=True) as (p,a):
        p.goto(a)
        p.tap('#sound')
        p.tap('#mail a')
        p.tap('.garden-start')
        assert p.evaluate('musicTrack.paused')
        for _ in range(2):
            choose(p,'딸기')
            p.tap('#send')
            assert not p.evaluate("Garden.read('story')")
        assert p.inner_text('.guide')=='사과'
        choose(p,'사과')
        send(p)
        p.tap('#send')
        assert p.inner_text('#listen')=='내 이야기'
        next_letter(p)
        choose(p,'곰')
        assert p.is_disabled('#send')
        choose(p,'고양이')
        send(p)
        next_letter(p)
        choose(p,'딸기','곰')
        p.tap('#send')
        assert '딸기' in p.inner_text('[data-slot="1"]')
        choose(p,'토끼')
        send(p)
        print('PASS wrong gift twice, picture hint, double tap, preserve correct slot',flush=True)
        p.tap('.home')
        p.wait_for_selector("#mail a")
        assert '누가 줬지?' in p.inner_text('#mail')
        p.tap('#mail a')
        p.tap('.garden-start')
        choose(p,'토끼','곰')
        p.tap('#hint')
        assert p.inner_text('.guide')=='곰'
        choose(p,'곰','토끼')
        send(p)
        next_letter(p)
        choose(p,'고양이','당근','토끼')
        p.tap('#send')
        assert p.is_disabled('#send')
        choose(p,'토끼','고양이')
        send(p)
        p.reload()
        p.tap('.garden-start')
        assert p.evaluate('StoryPath.resume()===6')
        choose(p,'고양이','딸기')
        assert not p.is_visible('#route')
        p.tap('#listen')
        assert p.is_visible('#route')
        p.reload()
        p.tap('.garden-start')
        assert '딸기' in p.inner_text('[data-slot="1"]')
        choose(p,'곰')
        send(p)
        assert p.evaluate('StoryPath.count()===6')
        next_letter(p)
        choose(p,'곰','당근','토끼')
        send(p)
        assert '곰이 토끼에게 당근을 줬어!'==p.inner_text('#clue')
        p.tap('.home')
        p.tap('#parent')
        assert '이야기 우체국 · 6 / 6' in p.inner_text('#contents')
        print('PASS home resume, receiver first, reply, free sentence and family record',flush=True)

def voice_and_replay():
    with browser(568,320) as (p,a):
        p.add_init_script('''window.words=[];
          speechSynthesis.speak=u=>{words.push(u.text);u.onend?.()};''')
        p.goto(a+'story.html')
        p.tap('.garden-start')
        choose(p,'사과')
        send(p)
        p.tap('#hint')
        choose(p,'사과')
        send(p)
        assert '혼자' not in p.inner_text('#prompt')
        assert p.evaluate('StoryPath.count()===1')
        next_letter(p)
        choose(p,'고양이')
        send(p)
        assert '혼자' in p.inner_text('#prompt')
        p.tap('[data-step="5"]')
        choose(p,'토끼')
        assert '무슨 선물' in p.evaluate('words.at(-1)')
        p.tap('#soeunSoundToggle')
        before=p.evaluate('words.length')
        p.tap('#listen')
        p.tap('#hint')
        assert p.evaluate('words.length')==before and p.is_visible('#route')
        for _ in range(6):
            p.locator('#choices button').first.tap()
        assert p.evaluate('StoryPath.count()===2')
        print('PASS replay, streak, voiced next question, muted clues and repeated taps',flush=True)

def sizes():
    with browser() as (p,a):
        p.goto(a+'game.html?game=story')
        p.tap('.garden-start')
        p.tap('[data-step="6"]')
        for w,h in [(320,568),(390,520),(450,540),(480,320),(568,320),(568,568),(760,576),(390,844),(780,360),(1024,768)]:
            p.set_viewport_size({'width':w,'height':h})
            hit(p,'main button')
            assert p.evaluate("""()=>{const r=document.querySelector('#route'), b=r.getBoundingClientRect(), d=document.querySelector('#puppy').getBoundingClientRect();
              return d.height>60 && b.bottom<=d.top && r.scrollWidth<=r.clientWidth+2 && Math.abs(d.width/d.height-1.5)<.12}""")
            print('PASS story',w,h,flush=True)
        choose(p,'고양이')
        assert p.evaluate("document.querySelector('#puppy').style.backgroundPosition.startsWith('50%')")
        choose(p,'딸기')
        assert p.evaluate("!document.querySelector('#puppy').style.backgroundPosition.startsWith('50%')")
        p.tap('#soeunSoundToggle')
        assert p.evaluate('musicTrack.paused')

if __name__=='__main__':
    letters()
    sizes()
    voice_and_replay()
