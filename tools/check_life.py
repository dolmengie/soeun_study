"""Stage picker, local progress and deep links for all four life adventures."""
from check_garden import browser
from check_clinic import alternate
from check_studios import hit


def map_links():
    with browser(320,568,reduced=True) as (p,a):
        p.goto(a)
        p.tap('#sound')
        for id,n,label in [('animals',18,'#stage'),('brush',8,'#brushStage'),
                           ('poop',5,'#poopStage'),('cooking',6,'#cookingStage')]:
            p.tap(f'[data-story="{id}"]')
            assert p.locator('.life-steps a').count()==n
            hit(p,'.life-steps a')
            p.locator('.life-steps a').last.tap()
            p.tap('.garden-start')
            assert str(n) in p.inner_text(label)
            assert p.evaluate('musicTrack.paused')
            p.tap('.home,#soeunHomeButton')
            p.wait_for_selector('#life-next')
            assert p.get_attribute('#life-next','href').endswith(f'step={n}')
            print('PASS home selection and stage resume',id,flush=True)
        p.tap('#life-next')
        p.tap('.garden-start')
        assert p.evaluate('cookingStage===6')
        p.tap('#soeunHomeButton')
        p.tap('#parent')
        assert '생활 모험에서 마친 단계' in p.inner_text('#contents')
        assert p.inner_text('#count')=='0'
        print('PASS family overview and no unearned stickers',flush=True)


def resume():
    with browser(568,320) as (p,a):
        p.goto(a)
        p.tap('[data-story=animals]')
        hit(p,'.life-steps a')
        p.tap('#close')
        p.tap('[data-story=cooking]')
        p.tap('.life-steps a:nth-child(2)')
        p.tap('.garden-start')
        p.tap('#cookingBegin')
        for food in p.evaluate("cookingRecipe.ingredients.map(el=>el[0])"):
            p.tap(f'[data-ingredient="{food}"]')
        p.tap('#cookingCookBtn')
        p.tap('#cookingAgain')
        assert 'step=3' in p.url
        p.reload()
        p.tap('.garden-start')
        assert p.evaluate('cookingStage===3')
        p.tap('#soeunHomeButton')
        p.tap('[data-story=cooking]')
        assert '★' in p.inner_text('.life-steps a:nth-child(2)')
        assert '3단계' in p.inner_text('.life-go')
        p.goto(a+'play.html?game=cooking&step=-1')
        p.tap('.garden-start')
        assert p.evaluate('cookingStage===1')
        print('PASS landscape, completed step, reload and invalid query',flush=True)


def guidance():
    with browser(320,568) as (p,a):
        p.goto(a+'animals.html?step=18')
        assert '기억했어' in p.inner_text('.garden-guide p')
        p.goto(a+'play.html?game=brush&step=8')
        assert '물컵' in p.inner_text('.garden-guide p')
        p.tap('.garden-start')
        p.tap('.garden-help')
        assert '물컵' in p.inner_text('.garden-caption')
        p.tap('#brushPaste')
        alternate(p)
        p.tap('#brushCup')
        for _ in range(p.locator('.brush-tooth.foamy').count()):
            p.locator('.brush-tooth.foamy').first.tap()
        assert p.is_visible('#brushResult') and '모든 동물' not in p.inner_text('#brushResult')
        assert p.evaluate("LifePath.total('brush')===1")
        p.tap('#brushContinue')
        p.tap('.garden-help')
        assert '한 번 더' in p.inner_text('.garden-caption')
        print('PASS dynamic help and last stage in isolation',flush=True)


def visitor_path():
    with browser(320,568) as (p,a):
        p.goto(a+'play.html?game=poop&step=2')
        p.tap('.garden-start')
        p.wait_for_selector('.poop-kid.doing')
        # Sample at the start of the next hop, before CSS easing moves the actor.
        delta=p.evaluate('''()=>new Promise(resolve=>{
          const actor=document.querySelector('.poop-kid')
          const start=actor.getBoundingClientRect()
          const observer=new MutationObserver(()=>{
            if(!actor.classList.contains('running')) return
            observer.disconnect()
            const end=actor.getBoundingClientRect()
            resolve(Math.hypot(end.x-start.x,end.y-start.y))
          })
          observer.observe(actor,{attributes:true,attributeFilter:['class']})
          setTimeout(()=>resolve(Infinity),3500)
        })''')
        assert delta<6,delta
        assert not p.locator('.visited').count()
        p.wait_for_function('!poopEnded')
        p.emulate_media(reduced_motion='reduce')
        p.tap('#replayVisit')
        p.wait_for_selector('.poop-kid.doing')
        assert not p.locator('.poop-kid img').count()
        assert p.locator('.poop-kid').evaluate('x=>x.getAnimations().length===0')
        print('PASS next hop starts at previous seat, no markers in flight, static replay',flush=True)

def reverse_visits():
    with browser(320,568) as (p,a):
        p.goto(a+'play.html?game=poop&step=5')
        assert '거꾸로' in p.inner_text('.garden-guide p')
        p.tap('.garden-start')
        p.wait_for_function('!poopEnded',timeout=18000)
        route=p.evaluate('[...visitPlan]')
        assert len(route)==3
        p.tap('[data-toilet="%s"]'%route[0])
        assert p.evaluate('poopDirty.size')==3
        assert '거꾸로' in p.inner_text('#poopMessage')
        for i in reversed(route):
            p.tap('[data-toilet="%s"]'%i)
        p.tap('#poopNext')
        assert not p.evaluate("LifePath.total('poop')")
        for step in range(3):
            p.tap('[data-wash="%s"]'%step)
        assert p.evaluate("LifePath.total('poop')===1")
        p.tap('#poopNext')
        assert p.evaluate('poopStage===1')
        print('PASS reverse recall, wrong order, washing and restart',flush=True)


if __name__=='__main__':
    visitor_path()
    reverse_visits()
    guidance()
    map_links()
    resume()
