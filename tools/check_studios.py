"""Replay the studios using browser touches from the project root."""
from check_garden import browser


def launch(p, addr, game):
    p.goto(addr + ('animals.html' if game == 'animals' else 'play.html?game=' + game))
    p.tap('.garden-start')
    p.evaluate('document.fonts.ready')


def hit(p, selector):
    bad = p.locator(selector).evaluate_all("""xs=>xs.filter(el=>{
      const r=el.getBoundingClientRect()
      return r.width<28 || r.height<28 || r.bottom>innerHeight+1 ||
        !el.contains(document.elementFromPoint(r.x+r.width/2,r.y+r.height/2))
    }).map(el=>[el.outerHTML.slice(0,80),el.getBoundingClientRect().toJSON()])""")
    assert not bad, (p.viewport_size, bad)


def clinic(p, addr):
    launch(p, addr, 'brush')
    p.evaluate("brushStage=2;brushStart()")
    tooth=p.locator('.rotten').first
    tooth.tap()
    assert not p.locator('.brush-tooth.foamy').count()
    p.tap('#brushPaste')
    tooth.tap()
    p.locator('.brush-tooth.foamy').first.tap()
    assert not p.locator('.brush-tooth.clean').count()
    for _ in range(p.locator('.brush-tooth.rotten').count()):
        tooth.tap()
    p.locator('.brush-tooth.foamy').first.tap()
    assert not p.locator('.brush-tooth.clean').count()
    p.tap('#brushCup')
    for _ in range(p.locator('.brush-tooth.foamy').count()):
        p.locator('.brush-tooth.foamy').first.tap()
    p.tap('#brushContinue')
    assert p.evaluate('brushStage===3&&!brushLoaded')
    # Start in a large landscape viewport and shrink while preserving play.
    p.set_viewport_size({'width':1024,'height':768})
    p.evaluate('brushStage=8;brushStart()')
    for w,h in [(320,568),(568,320)]:
        p.set_viewport_size({'width':w,'height':h})
        hit(p,'.brush-tooth')
        assert p.locator('.brush-tooth').first.bounding_box()['width']>=34
    p.tap('#brushPaste')
    p.locator('.brush-tooth.rotten').last.tap()
    assert not p.locator('.brush-tooth.foamy').count()
    for _ in range(p.locator('.brush-tooth.rotten').count()):
        p.locator('.brush-tooth.rotten').first.tap()
    assert p.evaluate("brushRemainingTargets().rotten===0")
    p.set_viewport_size({'width':390,'height':844})
    print('PASS clinic sequence, early rinse, cup, continue',flush=True)


def kitchen(p, addr):
    launch(p, addr, 'cooking')
    for stage in range(1,7):
        assert p.evaluate('cookingStage')==stage
        assert p.locator('#cookingIntroDish img').get_attribute('src').endswith(f'plate{stage-1}.webp')
        p.tap('#cookingBegin')
        recipe=p.evaluate('cookingRecipe.ingredients')
        if stage>1:
            p.tap('[data-ingredient="'+recipe[1][0]+'"]')
            assert not p.evaluate('cookingAdded.length')
            assert recipe[0][1] in p.inner_text('#cookingInstruction')
            p.tap('#cookingSub')
        for key,name in recipe:
            p.tap(f'[data-ingredient="{key}"]')
        p.tap('#cookingCookBtn')
        assert ('첫 요리부터' if stage==6 else '다음 요리') in p.text_content('#cookingAgain')
        p.tap('#cookingAgain')
    assert p.evaluate('cookingStage===1')
    print('PASS six dishes, wrong order, recipe hint and finish',flush=True)


def picnic(p, addr):
    launch(p, addr, 'animals')
    for stage in range(5):
        if stage:
            orders=p.locator('#mission span').evaluate_all('xs=>xs.map(x=>x.getAttribute("aria-label").split(" "))')
            assert len(orders)==(2 if stage<4 else 3)
            p.tap('#hint')
        else:
            orders=[['토끼','당근']]
        if stage>=3:
            assert '번째' in p.inner_text('#mission')
            p.tap('#hint')
            p.tap('#hint')
            for _ in range(2):
                p.locator('.food').first.tap()
                p.locator('.animal').filter(has_not_text=orders[0][0]).first.tap()
            assert orders[0][0] in p.inner_text('#mission')
            assert p.inner_text('#hint')=='주문 보기'
        for name,food in orders:
            p.locator('.food').filter(has=p.get_by_text(food,exact=True)).tap()
            p.locator('.animal').filter(has=p.get_by_text(name,exact=True)).tap()
        p.tap('#next')
    print('PASS five picnics, two and three orders, replay and hints',flush=True)


def washroom(p,addr):
    launch(p,addr,'poop')
    p.evaluate('poopStage=2;poopBegin()')
    p.wait_for_function('!poopEnded',timeout=10500)
    sequence=p.evaluate('[...poopDirty]')
    p.tap('[data-toilet="%s"]'%sequence[1])
    assert p.evaluate('poopDirty.size')==2
    p.tap('#replayVisit')
    p.wait_for_function('!poopEnded',timeout=10500)
    assert sequence==p.evaluate('[...poopDirty]')
    for i in sequence:
        p.tap('[data-toilet="%s"]'%i)
    p.tap('#poopNext')
    p.tap('[data-wash="2"]')
    assert not p.is_disabled('[data-wash="2"]')
    assert not p.evaluate("Garden.read('poop')")
    for step in range(3):
        p.tap('[data-wash="%s"]'%step)
    assert p.evaluate("Garden.read('poop')")
    p.tap('#poopNext')
    assert p.evaluate('poopStage')==3
    print('PASS visit order, same replay, hand washing, sticker and advance',flush=True)


def screens():
    with browser(reduced=True) as (p,a):
        p.goto(a)
        p.evaluate("Garden.save('level','challenge')")
        for w,h in [(320,568),(568,320),(390,844),(780,360),(1024,768)]:
            p.set_viewport_size({'width':w,'height':h})
            launch(p,a,'animals')
            hit(p,'.animal,.food,#hint')
            launch(p,a,'brush')
            p.evaluate('brushStage=8;brushStart()')
            hit(p,'.brush-tooth')
            launch(p,a,'poop')
            p.evaluate('poopStage=6;poopBegin();fitCards()')
            hit(p,'.poop-toilet')
            launch(p,a,'cooking')
            p.evaluate('cookingStage=6;cookingPickRecipe()')
            hit(p,'#cookingBegin')
            p.tap('#cookingBegin')
            assert p.locator('.cooking-chef .pal').is_visible()
            hit(p,'.cooking-option,#cookingSub')
            assert p.locator('.cooking-option').evaluate_all('xs=>xs.every(b=>b.scrollHeight<=b.clientHeight+1)')
            print('PASS studios',w,h,flush=True)


if __name__=='__main__':
    with browser(390,844) as (page,address):
        clinic(page,address)
        kitchen(page,address)
        picnic(page,address)
        washroom(page,address)
    screens()
