(() => {
  const el = (id) => document.getElementById(id);
  const fruit = [
    ['🍎', '사과'],
    ['🍇', '포도'],
    ['🍋', '레몬'],
    ['🍓', '딸기'],
    ['🍌', '바나나'],
    ['🫐', '블루베리'],
  ];
  // A full repeat is always visible. Later stations leave a gap inside the second group.
  const rules = [
    [0, 1],
    [0, 0, 1],
    [0, 1, 2],
    [0, 1, 1],
    [0, 1, 0, 2],
  ];
  let step = 0,
    answer,
    gap,
    row,
    unit,
    solved = false,
    leaving = false;
  function shuffle(arr) {
    const list = arr.slice();
    for (let i = list.length - 1; i > 0; i--) {
      const j = Math.floor(Math.random() * (i + 1));
      [list[i], list[j]] = [list[j], list[i]];
    }
    return list;
  }
  function paint() {
    el('train').innerHTML = row
      .map((item, i) => {
        const blank = i === gap && !solved;
        return (
          '<div class="wagon ' +
          (blank ? 'empty' : '') +
          '" role="img" aria-label="' +
          (blank ? '빈 칸' : item[1]) +
          '">' +
          (blank ? '?' : World.pic(item[0])) +
          '</div>'
        );
      })
      .join('');
  }
  function station() {
    solved = leaving = false;
    const index = step + (Garden.easy ? 0 : 2);
    const rule = rules[index % rules.length],
      pool = step ? shuffle(fruit) : fruit;
    unit = rule.map((i) => pool[i]);
    row = [...unit, ...unit];
    gap = index < 3 ? row.length - 1 : unit.length + Math.floor(Math.random() * unit.length);
    answer = row[gap];
    el('train').className = '';
    el('question').textContent = '빈 칸에 어떤 과일을 실을까?';
    el('round').textContent = step + 1 + '번째 역';
    el('depart').hidden = true;
    el('repeat').hidden = false;
    el('cargo').replaceChildren();
    for (const item of shuffle(pool.slice(0, index === 0 ? 2 : 3))) {
      const b = document.createElement('button');
      b.innerHTML = World.pic(item[0]) + '<span>' + item[1] + '</span>';
      b.onclick = () => choose(item, b);
      el('cargo').append(b);
    }
    paint();
  }
  function hint() {
    const words = unit.map((f) => f[1]).join(', ');
    el('question').textContent = words + ' 순서가 반복돼!';
    Garden.speak(words + '. 한 번 더!', 'ko-KR');
    Array.from(el('train').children)
      .slice(0, unit.length)
      .forEach((w, i) => {
        w.classList.add('hint');
        if (!Garden.reduce.matches)
          w.animate([{ translate: '0 0' }, { translate: '0 -20%' }, { translate: '0 0' }], {
            delay: i * 440,
            duration: 430,
          });
      });
  }
  function choose(item, b) {
    if (solved) return;
    if (answer !== item) {
      b.classList.add('tried');
      el('question').textContent = '앞칸과 같은 순서로 해 볼까?';
      window.soeunAudio.play('wrong');
      const match = el('train').children[gap - unit.length];
      match.classList.add('hint');
      World.pop(match);
      return;
    }
    solved = true;
    World.flight(b, el('train').children[gap], World.pic(item[0]));
    paint();
    el('question').textContent = answer[1] + '! 같은 순서가 두 번이야.';
    el('repeat').hidden = true;
    el('depart').hidden = false;
    el('cargo')
      .querySelectorAll('button')
      .forEach((btn) => (btn.disabled = true));
    window.soeunAudio.play('win');
    Garden.award();
  }
  el('repeat').onclick = hint;
  el('depart').onclick = () => {
    if (leaving || !solved) return;
    leaving = true;
    step++;
    el('train').classList.add('depart');
    window.soeunAudio.play('drive');
    setTimeout(station, Garden.reduce.matches ? 0 : 720);
  };
  Garden.begin('pattern', station);
})();
