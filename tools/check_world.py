"""New scenes, music transport, local settings, mobile sizes. Run from the project root."""
from check_garden import browser, stroke

def sound():
    with browser() as (p,addr):
        p.goto(addr)
        links=p.locator('.toy').evaluate_all('xs=>Object.fromEntries(xs.map(e=>[e.dataset.id,e.href]))')
        p.add_init_script("""window.sayCount=0;
          if(window.speechSynthesis)speechSynthesis.speak=u=>{window.lastSpeech=u;sayCount++};
          window.volumes=[];
          const original=AudioParam.prototype.setTargetAtTime;
          AudioParam.prototype.setTargetAtTime=function(v,...args){volumes.push(v);return original.call(this,v,...args)}""")
        for id,href in links.items():
            p.goto(href)
            p.wait_for_selector('.garden-start')
            assert not p.locator('audio').count()
            p.tap('.garden-start')
            p.wait_for_function("musicTrack.readyState>=2&&musicTrack.currentTime>0.06")
            assert p.evaluate("id=>musicTrack.src.endsWith('/'+id+'.mp3')&&musicTrack.loop",id)
            p.tap('#musicToggle')
            assert p.evaluate("musicTrack.paused&&Garden.read('sound')!=='off'")
            p.tap('#musicToggle')
            p.wait_for_function("!musicTrack.paused")
            mute='.world-nav :is(#rabbitSoundToggle,#practiceSoundToggle,#soeunSoundToggle)'
            p.tap(mute)
            assert p.evaluate("musicTrack.paused&&Garden.read('sound')==='off'")
            if id=='echo':
                p.wait_for_selector('#pads button:enabled')
                assert p.evaluate('volumes.includes(0.028)')
            if id=='pattern':
                p.tap('#repeat')
                assert p.evaluate('sayCount')==0
            p.tap(mute)
            p.wait_for_function("!musicTrack.paused")
            p.tap('.garden-help')
            assert p.evaluate('sayCount>0&&volumes.at(-1)<.1')
            p.evaluate('lastSpeech.onend()')
            assert p.evaluate('volumes.at(-1)>.3')
            p.evaluate("window.dispatchEvent(new Event('pagehide'))")
            assert p.evaluate('musicTrack.paused')
            p.evaluate("window.dispatchEvent(new Event('pageshow'))")
            p.wait_for_function("!musicTrack.paused")
            print('PASS music',id,flush=True)
        p.goto(addr+'game.html?game=drawing')
        p.wait_for_url('**/play.html?game=drawing')
        p.tap('.garden-start')
        p.tap('#brushSize')
        stroke(p,'#pad')
        assert p.evaluate('drawn&&ctx.lineWidth===12')
        p.tap('#undoInk')
        assert not p.evaluate('drawn')
        p.evaluate("rabbitSfx('win');rabbitSoundToggle()")
        stroke(p,'#pad')
        assert p.evaluate('!rabbitSoundOn&&rabbitMasterGain.gain.value===0')
        p.tap('#practiceSoundToggle')
        p.tap('#musicToggle')
        p.goto(addr+'game.html?game=pattern')
        p.wait_for_url('**/pattern.html')
        p.tap('.garden-start')
        assert p.evaluate('musicTrack.paused')
        print('PASS old links, ink controls and music persistence',flush=True)

def touch():
    with browser(320,568,reduced=True) as (p,addr):
        p.goto(addr)
        p.evaluate("Garden.save('sound','off')")
        for w,h in [(320,568),(568,320),(780,360),(390,844),(1024,768)]:
            p.set_viewport_size({'width':w,'height':h})
            p.goto(addr+'play.html?game=writing')
            p.tap('.garden-start')
            p.evaluate('document.fonts.ready')
            assert p.evaluate("""()=>{
              for(lang of ['ko','en'])for(idx=0;idx<sets[lang].length;idx++){
                show();
                if($('word').innerText!==sets[lang][idx][0])return false;
                if([...$('word').children].some(el=>{
                  const r=el.getBoundingClientRect();
                  return !el.contains(document.elementFromPoint(r.x+r.width/2,r.y+r.height/2))
                }))return false;
              }
              return true;
            }"""),(w,'word buttons')
            for game,prepare,selector,count in [
                ('tree','for(let i=0;i<7;i++)document.querySelector("#nextBtn").click()','[data-plot],[data-seed],[data-tool]',19),
                ('rabbit','rabbitStage=6;rabbitBegin()','.rabbit-hole',16),
                ('spot','','.spot-photo-wrap',2),
                ('number','numberStage=14;const random=Math.random;let calls=0;Math.random=()=>++calls===2?0.99:random();numberNew();Math.random=random','.number-item',9),
                ('pattern','','#cargo button',2),
                ('cooking','cookingStage=6;cookingPickRecipe();cookingBegin()','.cooking-option',7)]:
                p.goto(addr+('play.html?game='+game if game not in ['tree','pattern'] else game+'.html'))
                p.tap('.garden-start')
                if game=='cooking':
                    assert p.evaluate("""()=>[1,2,3,4,5,6,8,9,10].every(n=>{
                      cookingStage=n;cookingPickRecipe();
                      const b=$('cookingBegin').getBoundingClientRect();
                      const clip=document.querySelector('.cooking-intro').getBoundingClientRect();
                      return b.top>=clip.top-1 && b.bottom<=Math.min(clip.bottom,innerHeight)+1;
                    })"""),(w,h,'cooking intro')
                if prepare:p.evaluate(prepare)
                p.wait_for_timeout(110)
                items=p.locator(selector)
                assert items.count()==count,(w,game,items.count())
                assert items.evaluate_all("""xs=>xs.every(b=>{
                  const r=b.getBoundingClientRect();
                  return r.width>=30&&r.height>=30&&b.contains(document.elementFromPoint(r.x+r.width/2,r.y+r.height/2))
                })"""),(w,h,game)
                if game=='spot':
                    assert items.first.bounding_box()['width']>=180
            print('PASS late scenes',w,h,flush=True)

if __name__=='__main__':
    sound()
    touch()
