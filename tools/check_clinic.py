"""Touch gestures using real Chromium input, plus the tap alternative."""
from check_garden import browser

def stroke(p, tooth, dy, dx=0, cancel=False):
    rect=tooth.bounding_box()
    x,y=rect['x']+rect['width']/2,rect['y']+rect['height']/2
    c=p.context.new_cdp_session(p)
    def send(event,points):
        c.send('Input.dispatchTouchEvent',{'type':event,'touchPoints':points})
    send('touchStart',[dict(x=x,y=y)])
    send('touchMove',[dict(x=x+dx,y=y+dy)])
    send('touchCancel' if cancel else 'touchEnd',[])
    c.detach()
    p.wait_for_timeout(55)

def row_target(p,top):
    return p.locator('.brush-tooth.rotten').first if top else p.locator('.brush-tooth.rotten').last

def alternate(p,swipe=False):
    n=p.locator('.brush-tooth.rotten').count()
    for i in range(n):
        top=i%2==0
        t=row_target(p,top)
        if swipe:stroke(p,t,22 if top else -22)
        else:
            t.tap()
            p.tap('#brushRetry' if top else '#brushDemo')
        assert p.locator('.brush-tooth.rotten').count()==n-i-1

def rinse(p):
    p.tap('#brushCup')
    for _ in range(p.locator('.brush-tooth.foamy').count()):
        p.locator('.brush-tooth.foamy').first.tap()
    p.wait_for_selector('#brushResult.show')

def exercise(w,h):
    with browser(w,h) as (p,a):
        p.goto(a+'play.html?game=brush&step=8')
        p.tap('.garden-start')
        p.tap('#brushPaste')
        for t in [row_target(p,False),row_target(p,True),row_target(p,True)]:
            t.tap()
        assert p.locator('.rotten').count()==4
        p.tap('#brushDemo')
        stroke(p,row_target(p,True),-23)
        stroke(p,row_target(p,True),0,24)
        stroke(p,row_target(p,True),22,cancel=True)
        assert p.locator('.rotten').count()==4
        assert not p.locator('.clinic-pointer').count()
        print('PASS wrong row, taps, direction, sideways and cancel',w,h,flush=True)
        alternate(p,True)
        p.locator('.brush-tooth.foamy').first.tap()
        assert not p.locator('.brush-tooth.clean').count()
        rinse(p)
        assert p.evaluate("LifePath.total('brush')===1")
        p.wait_for_function("document.activeElement.id==='brushContinue'")
        # A delayed compatibility mouse event has no corresponding press on the sheet.
        assert p.evaluate('''()=>{
          const again=document.getElementById("brushAgain")
          const prevented=!again.dispatchEvent(new MouseEvent("mousedown",{bubbles:true,cancelable:true,detail:1}))
          again.dispatchEvent(new MouseEvent("click",{bubbles:true,cancelable:true,detail:1}))
          return prevented && document.activeElement.id==="brushContinue" && document.querySelector("#brushResult.show")!==null
        }''')
        p.keyboard.press('Shift+Tab')
        assert not p.evaluate("document.activeElement.closest('.brush-bottom,.brush-tools')!==null")
        p.tap('#brushAgain')
        assert not p.evaluate("document.querySelector('.brush-tools').inert")
        assert p.evaluate('brushStage===8 && !brushLoaded')
        print('PASS alternate swipes, cup, success and replay',w,h,flush=True)
        p.tap('#soeunHomeButton')
        p.tap('[data-story=brush]')
        assert p.locator('.life-steps img').count()==8
        assert '★' in p.inner_text('.life-steps a:last-child')
        print('PASS face picker and progress',w,h,flush=True)

def selected_demo():
    with browser(320,568,reduced=True) as (p,a):
        p.goto(a+'play.html?game=brush')
        p.tap('.garden-start')
        p.tap('#brushPaste')
        p.tap('#brushCup')
        assert p.get_attribute('#brushCup','aria-pressed')=='false'
        assert '얼룩' in p.inner_text('#brushMessage')
        p.evaluate('brushStage=8;brushStart()')
        p.tap('#brushPaste')
        second=p.locator('.rotten').nth(1)
        target=second.get_attribute('data-tooth')
        second.tap()
        for button in ['#brushTool','#brushCup']:
            p.tap(button)
            assert p.locator('.example,.chosen').count()==1
            assert p.get_attribute('.example.chosen','data-tooth')==target
            assert not p.locator('.clinic-pointer').count()
        p.tap('#brushRetry')
        p.tap('#brushRetry')
        assert p.locator('.brush-tooth.foamy').count()==1
        assert p.get_attribute('.brush-tooth.foamy','data-tooth')==target
        print('PASS early cup, selected demo, reduced motion and double tap',flush=True)

if __name__=='__main__':
    selected_demo()
    exercise(320,568)
    exercise(568,320)
