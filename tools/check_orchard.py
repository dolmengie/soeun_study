"""Touch the real controls, starting with an empty local profile. Run from the repo root."""
from check_garden import browser


def count(p):
    return p.locator('.goods').evaluate_all('xs => xs.map(x => x.childElementCount)')


def trail():
    with browser() as (p, addr):
        p.goto(addr)
        p.tap('.resume')
        p.tap('.garden-start')
        n = p.locator('.number-item').count()
        p.get_by_role('button', name=str(n), exact=True).tap()
        p.tap('#shareFruit')
        p.tap('.garden-start')
        p.wait_for_function("musicTrack.currentTime > .06 && musicTrack.loop")
        p.tap('#musicToggle')
        assert p.evaluate('musicTrack.paused')
        p.tap('#musicToggle')
        p.tap('#soeunSoundToggle')
        assert p.evaluate("musicTrack.paused && Garden.read('sound')==='off'")
        p.tap('#soeunSoundToggle')
        p.wait_for_function('!musicTrack.paused')
        for i, (side, moves, expected) in enumerate([
            (0, 1, [2, 2]), (1, 2, [3, 3]), (0, 2, [4, 4]),
            (1, 2, [3, 2]), (0, 2, [3, 4]), (1, 3, [5, 3])
        ], 1):
            assert p.url.endswith('round=' + str(i))
            assert p.is_disabled('#send')
            if i == 1:
                for wrong in [1, 0]:
                    p.tap(f'#side{wrong} button')
                    p.tap('#send')
                    assert p.is_hidden('#nextRound') and p.is_disabled('#send')
                assert p.locator('#side0.hint').count() == 1
            for _ in range(moves):
                p.tap(f'#side{side} button')
                assert sum(count(p)) == sum(expected)
            assert count(p) == expected
            p.tap('#send')
            assert not p.locator('.flight').count()
            assert p.is_visible('#nextRound') and p.locator('.basket:disabled').count() == 2
            assert p.evaluate('OrchardPath.count()') == i + 1
            p.tap('#nextRound')
        p.wait_for_selector('#journey')
        assert p.locator('#count').inner_text() == '1'
        assert '다시' in p.inner_text('.resume')
        p.tap('#parent')
        assert '7 / 7' in p.inner_text('#contents')
        print('PASS count, 6 deliveries, hints, sound, home, family and sticker', flush=True)
        p.goto(addr + 'orchard.html?round=5')
        p.tap('.garden-start')
        order, original = p.inner_text('#order'), count(p)
        for _ in range(5):
            p.tap('#side0 button')
            p.tap('#reset')
            assert p.inner_text('#order') == order and count(p) == original
        # Revisiting and solving an old order must not displace a pending one.
        p.evaluate("Garden.save('market.4','');Garden.save('market.resume','4')")
        p.reload()
        p.tap('.garden-start')
        assert p.evaluate('OrchardPath.resume()') == 4
        direction = 0 if count(p)[0] == 5 else 1
        for _ in range(2):
            p.tap(f'#side{direction} button')
        p.tap('#send')
        assert p.is_visible('#nextRound') and p.evaluate('OrchardPath.resume()') == 4
        print('PASS same order and baskets on retry', flush=True)


def sizes():
    with browser(reduced=True) as (p, addr):
        for w, h in [(320, 568), (568, 320), (390, 844), (780, 360), (1024, 768)]:
            p.set_viewport_size({'width': w, 'height': h})
            p.goto(addr + 'orchard.html?round=6')
            p.tap('.garden-start')
            p.evaluate('document.fonts.ready')
            assert p.evaluate("""() => document.body.scrollWidth<=innerWidth &&
              [...document.querySelectorAll('#stops a, .basket, #order, .controls button:not([hidden])')].every(b=>{
                const r=b.getBoundingClientRect();
                return r.bottom<=innerHeight && r.top>=0 &&
                  b.contains(document.elementFromPoint(r.x+r.width/2, r.y+r.height/2))
              })"""), (w, h)
            p.tap('#clue')
            assert p.locator('#side1.hint').count() == 1
            for _ in range(2):
                p.tap('#side0 button')
            assert count(p) == [0, 8] and p.is_disabled('#side0 button')
            assert not p.locator('.flight').count()
            assert p.locator('.goods .model').evaluate_all('''xs=>xs.every(el=>{
                const b=el.getBoundingClientRect()
                return el.closest('button').contains(document.elementFromPoint(b.x+b.width/2,b.y+b.height/2))
            })'''), (w, h)
            p.locator('.goods .model').first.tap()
            assert count(p) == [1, 7]
            p.tap('.home')
            p.wait_for_selector('.resume')
            assert p.get_attribute('.resume', 'href').endswith('=6')
            p.locator('.places a').first.tap()
            p.tap('.garden-start')
            assert p.get_attribute('#goMarket', 'href').endswith('=6')
            n = p.locator('.number-item').count()
            p.get_by_role('button', name=str(n), exact=True).tap()
            assert p.get_attribute('#shareFruit', 'href').endswith('=6')
            p.tap('#shareFruit')
            p.wait_for_url('**/orchard.html?round=6')
            print('PASS controls, reduced motion, resume through counting', w, h, flush=True)


if __name__ == '__main__':
    trail()
    sizes()
