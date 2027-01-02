"""Play the public picnic controls, derive solutions only from displayed order cards."""
from check_garden import browser
from check_studios import hit

def cards(p):
    return p.locator('[data-order]').evaluate_all('xs=>xs.map(e=>e.getAttribute("aria-label").split(" "))')

def solve(menu,n):
    if n>=14:
        assert sorted(x[-1] for x in menu)==['1개','2개','3개']
        return sorted(menu,key=lambda x:x[-1],reverse=n>=17)
    return menu[::-1] if n>=10 else menu

def pick(p,order):
    name,food=order[:2]
    p.locator('.food').filter(has=p.get_by_text(food,exact=True)).tap()
    p.locator('.animal').filter(has=p.get_by_text(name,exact=True)).tap()

def play(p,a,n):
    p.goto(a+'animals.html?step='+str(n))
    p.tap('.garden-start')
    menu=cards(p)
    solution=solve(menu,n)
    if n>=14:
        assert menu!=solution
        assert '★' in p.get_attribute('#tip','data-rule')
    assert len({x[1] for x in menu})==len(menu)
    for order in solution:
        p.tap('#demo')
        assert order[0]==p.inner_text('.animal.marked')
        assert order[1]==p.inner_text('.food.pair')
        assert p.locator('[data-order].pair').count()==1
        assert not p.locator('.fed').count()
    p.tap('#hint')
    assert not p.locator('.marked,.pair,.target,[data-order]').count()
    if n>=10:
        pick(p,solution[-1])
        pick(p,solution[-1])
        assert not p.locator('.fed').count()
        assert p.inner_text('.marked')==solution[0][0]
        p.tap('#hint')
        p.tap('#hint')
        assert not p.locator('.marked,.target,.pair').count()
    for k,order in enumerate(solution):
        pick(p,order)
        assert p.locator('.fed').count()==k+1
        if k==0:
            if n==18:
                p.reload()
                p.tap('.garden-start')
                assert p.locator('.fed').count()==1
                assert p.is_visible('#stage')
            else:
                p.tap('#hint')
            assert cards(p)==[x for x in menu if x!=order]
            p.tap('#hint')
    p.wait_for_selector('#win.show')
    assert p.evaluate("n=>LifePath.done('animals',n)",n)
    hit(p,'#next,#again,#gardenLeave')
    p.tap('#again')
    assert cards(p)==menu
    print('PASS order, demo, correction, remaining orders, replay',n,flush=True)

def completed():
    with browser(320,568) as (p,a):
        p.goto(a)
        p.evaluate("LifePath.stages('animals').forEach(i=>LifePath.complete('animals',i))")
        p.goto(a+'animals.html')
        p.tap('.garden-start')
        pick(p,['토끼','당근'])
        assert p.locator('.flight').count()==1
        p.tap('#next')
        assert p.inner_text('#stage')=='2단계'
        assert p.evaluate("LifePath.total('animals')===18")
        print('PASS tap flight and complete album replay advances',flush=True)


def gestures():
    with browser(320,568) as (p,a):
        p.goto(a+'animals.html')
        p.tap('.garden-start')
        def center(selector):
            r=p.locator(selector).bounding_box()
            return dict(x=r['x']+r['width']/2,y=r['y']+r['height']/2)
        client=p.context.new_cdp_session(p)
        def send(action,point=None):
            client.send('Input.dispatchTouchEvent',dict(type=action,touchPoints=[point] if point else []))
        for cancel in (True,False):
            send('touchStart',center('[data-food="🥕"]'))
            send('touchMove',center('.animal.target'))
            p.wait_for_selector('#ghost:visible')
            assert p.locator('.near.target').count()==1
            assert p.locator('[data-look=left],[data-look=right]').count()>0
            send('touchCancel' if cancel else 'touchEnd')
            assert not p.is_visible('#ghost')
            if cancel:assert '다시' in p.inner_text('#tip')
            if cancel:assert not p.locator('.fed,.near,[data-look],.food[aria-pressed=true]').count()
        p.wait_for_selector('#win.show')
        assert p.evaluate("LifePath.total('animals')===1")
        p.tap('#next')
        assert not p.is_visible('#gardenReward')
        print('PASS touch tracking, cancellation, drop and stage controls',flush=True)

def quick_demo():
    with browser(320,568) as (p,a):
        p.goto(a+'animals.html?step=18')
        p.tap('.garden-start')
        pick(p,cards(p)[0])
        assert not p.locator('.fed').count()
        # Two activations in one frame catch an animation still in flight.
        assert p.evaluate('''()=>{
          document.getElementById('demo').click()
          const showing=document.querySelector('.flight')!==null
          document.getElementById('hint').click()
          return showing && !document.querySelector('.flight,.marked,.pair,.target')
        }''')
        p.tap('#hint')
        assert p.evaluate("JSON.parse(Garden.read('picnic.v1.18.easy')).assisted")
        print('PASS no credit before start and no demo animation during recall',flush=True)

if __name__=='__main__':
    quick_demo()
    gestures()
    completed()
    with browser(320,568,reduced=True) as (p,a):
        p.goto(a)
        p.tap('#sound')
        for n in [4,9,10,13,14,16,17,18]:
            p.set_viewport_size({'width':320,'height':568} if n%2 else {'width':568,'height':320})
            play(p,a,n)
            assert p.evaluate("musicTrack.paused")
