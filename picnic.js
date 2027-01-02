(() => {
  'use strict';
  const $ = (id) => document.getElementById(id);
  const foodNames = {
    '🥕': '당근',
    '🥬': '상추',
    '🍎': '사과',
    '🌽': '옥수수',
    '🍌': '바나나',
    '🍇': '포도',
    '🍉': '수박',
    '🍃': '나뭇잎',
    '🎋': '대나무',
    '🐟': '물고기',
    '🦴': '뼈다귀',
    '🍯': '꿀',
    '🌾': '건초',
    '🌰': '도토리',
    '🥩': '고기',
    '🪷': '연꽃',
    '🌻': '해바라기씨',
    '🌵': '선인장',
  };
  const levels = [
    ['🥕', ['🥬', '🍎', '🌽']],
    ['🍌', ['🥕', '🍇', '🍉']],
    ['🍃', ['🍌', '🥕', '🍎']],
    ['🎋', ['🍎', '🍌', '🥕']],
    ['🍃', ['🍉', '🥕', '🍌']],
    ['🐟', ['🥕', '🍎', '🍌']],
    ['🦴', ['🍌', '🥕', '🍇']],
    ['🐟', ['🌽', '🍎', '🥬']],
    ['🍯', ['🥕', '🍉', '🍇']],
    ['🌾', ['🐟', '🍌', '🍎']],
    ['🌽', ['🍯', '🥕', '🍇']],
    ['🥬', ['🦴', '🍌', '🍉']],
    ['🌰', ['🐟', '🌽', '🍎']],
    ['🥩', ['🍃', '🍯', '🥕']],
    ['🍃', ['🥩', '🍌', '🌰']],
    ['🪷', ['🌰', '🍯', '🐟']],
    ['🌻', ['🥩', '🥬', '🍉']],
    ['🌵', ['🐟', '🍯', '🌽']],
  ].map(([food, others], i) => ({
    food,
    others,
    name: LifePath.games.animals.friends[i],
    foodName: foodNames[food],
  }));
  const shuffled = (list) => {
    for (let i = list.length - 1; i > 0; i--) {
      const j = Math.floor(Math.random() * (i + 1));
      [list[i], list[j]] = [list[j], list[i]];
    }
    return list;
  };
  const pal = (i) =>
    '<i class="pal" style="background-position:' +
    (i % 5) * 25 +
    '% ' +
    (Math.floor(i / 5) * 100) / 3 +
    '%"></i>';
  const say = (message) => {
    $('tip').textContent = message;
    Garden.speak(message);
  };
  let stage = LifePath.initial('animals') - 1,
    orders,
    index,
    drag,
    picked,
    ready,
    misses,
    rule,
    cards,
    group,
    foods,
    goal,
    demoIndex,
    assisted,
    ended,
    streak = 0;
  const stars = () => rule.mode === 'up' || rule.mode === 'down';
  const buttonFor = (i) => document.querySelector('.animal[data-i="' + i + '"]');
  const trayFor = (i) => document.querySelector('.food[data-food="' + levels[i].food + '"]');
  function clearDemo() {
    // Stop the sample before the cards fold, including the landing bounce.
    document.querySelectorAll('.flight').forEach((node) => {
      node.getAnimations().forEach((a) => a.cancel());
      node.remove();
    });
    document
      .querySelectorAll('.animal.marked .pal')
      .forEach((pal) => pal.getAnimations().forEach((a) => a.cancel()));
    document.querySelectorAll('.marked,.pair').forEach((e) => e.classList.remove('marked', 'pair'));
  }
  function demonstrate(pos) {
    assisted = true;
    save();
    clearDemo();
    const i = orders[pos],
      L = levels[i],
      animal = buttonFor(i),
      food = trayFor(i);
    animal.classList.add('marked');
    food.classList.add('pair');
    const card = document.querySelector('[data-order="' + i + '"]');
    card?.classList.add('pair');
    if (!Garden.reduce.matches) World.flight(food, animal.querySelector('.pal'), World.pic(L.food));
    soeunAudio.play('chime' + pos);
    say(pos + 1 + '번째, ' + L.name + '에게 ' + L.foodName + '!');
  }
  function look(x, y) {
    const hit = document.elementFromPoint(x, y);
    document.querySelectorAll('.animal:not(:disabled) .pal').forEach((el) => {
      const r = el.getBoundingClientRect(),
        dx = x - r.left - r.width / 2;
      el.dataset.look =
        Garden.reduce.matches || Math.abs(dx) < r.width * 0.16 ? '' : dx < 0 ? 'left' : 'right';
      el.parentElement.classList.toggle('near', !!picked && el.parentElement.contains(hit));
    });
  }
  function relax() {
    document.querySelectorAll('.animal .pal').forEach((el) => delete el.dataset.look);
    document.querySelectorAll('.near').forEach((el) => el.classList.remove('near'));
  }
  const current = () => levels[orders[index]];
  function reset() {
    relax();
    drag = null;
    picked = null;
    $('ghost').hidden = true;
    document.querySelectorAll('.food').forEach((el) => el.setAttribute('aria-pressed', 'false'));
  }
  function prompt(voice = true) {
    const i = orders[index],
      L = current();
    $('mission').innerHTML =
      '<span>' +
      (index + 1) +
      ' / ' +
      orders.length +
      '</span>' +
      World.face(i) +
      World.pic(L.food) +
      '<b>' +
      L.name +
      '에게 ' +
      L.foodName +
      ' 주기</b>';
    $('hint').textContent = stage >= 3 || (!Garden.easy && stage) ? '주문 보기' : '다시 듣기';
    document
      .querySelectorAll('.animal')
      .forEach((el) => el.classList.toggle('target', Number(el.dataset.i) === i));
    if (voice) say(L.name + '에게 ' + L.foodName + ' 선물하기!');
  }
  function hint() {
    if (!ready) return;
    prompt(false);
    demonstrate(index);
  }
  const draftKey = () => 'picnic.v1.' + (stage + 1) + (Garden.easy ? '.easy' : '.challenge');
  function save() {
    Garden.save(draftKey(), JSON.stringify({ cards, group, foods, index, assisted }));
  }
  function sequence(menu) {
    if (stars()) {
      const direction = rule.mode === 'up' ? 1 : -1;
      return [...menu].sort((a, b) => direction * (a.rank - b.rank)).map((c) => c.i);
    }
    return (rule.mode === 'reverse' ? [...menu].reverse() : menu).map((c) => c.i);
  }
  function restore(n) {
    try {
      const d = JSON.parse(Garden.read(draftKey()));
      const unique = (items, size, ok) =>
        Array.isArray(items) && items.length === size && new Set(items).size === size && items.every(ok);
      if (
        !d ||
        !Number.isInteger(d.index) ||
        d.index < 0 ||
        d.index >= n ||
        !unique(d.group, 6, (i) => Number.isInteger(i) && !!levels[i]) ||
        !unique(d.foods, 4, (f) => Object.hasOwn(foodNames, f) && typeof f === 'string') ||
        !unique(
          d.cards.map((c) => c.rank),
          n,
          (k) => [1, 2, 3].includes(k),
        ) ||
        !unique(
          d.cards.map((c) => c.i),
          n,
          (i) => d.group.includes(i) && d.foods.includes(levels[i].food),
        ) ||
        !d.cards.some((c) => c.i === stage)
      )
        return false;
      orders = sequence(d.cards);
      ({ cards, group, foods, index } = d);
      assisted = !!d.assisted;
      return true;
    } catch {
      return false;
    }
  }
  function prepare() {
    rule = LifePath.picnicRule(stage + 1);
    const first = stage;
    const n = stage === 0 ? 1 : Garden.easy && (stage < 4 || stage === 9) ? 2 : 3;
    if (restore(n)) return;
    const others = shuffled(levels.map((_, i) => i).filter((i) => i !== first));
    const list = [first];
    for (const i of others) {
      if (list.length === n) break;
      if (!list.some((j) => levels[j].food === levels[i].food)) list.push(i);
    }
    // Star counts label the original cards, never their screen positions.
    const ranks = shuffled([1, 2, 3]);
    cards = list.map((i, k) => ({ i, rank: ranks[k] }));
    if (stars()) {
      const direction = rule.mode === 'up' ? 1 : -1;
      if (cards.every((card, i) => !i || direction * (card.rank - cards[i - 1].rank) > 0))
        cards.push(cards.shift());
    }
    orders = sequence(cards);
    group = shuffled([...list, ...others.filter((i) => !list.includes(i)).slice(0, 6 - n)]);
    const food = orders.map((i) => levels[i].food);
    for (const f of [...levels[first].others, '🍎', '🍌', '🍇', '🥕']) {
      if (food.length === 4) break;
      if (!food.includes(f)) food.push(f);
    }
    foods = shuffled(food);
  }
  function start(repeat = false) {
    index = misses = 0;
    ended = false;
    assisted = repeat;
    if (!repeat) prepare();
    LifePath.enter('animals', stage + 1);
    save();
    reset();
    $('win').classList.remove('show');
    if ($('gardenReward')) $('gardenReward').hidden = true;
    document.querySelector('main').inert = false;
    $('stage').textContent = stage + 1 + '단계';
    $('tip').dataset.rule =
      stage === 0 ? '' : stars() ? (rule.mode === 'up' ? '★ → ★★ → ★★★' : '★★★ → ★★ → ★') : rule.symbol;
    $('animals').innerHTML = group
      .map(
        (i) =>
          `<button class="animal" data-i="${i}" aria-label="${levels[i].name}">${pal(i)}<span>${levels[i].name}</span></button>`,
      )
      .join('');
    $('foods').innerHTML = foods
      .map(
        (f) =>
          '<button class="food" data-food="' +
          f +
          '"><span>' +
          World.pic(f) +
          '</span><small>' +
          foodNames[f] +
          '</small></button>',
      )
      .join('');
    orders.slice(0, index).forEach((i) => markFed(buttonFor(i)));
    ready = orders.length === 1;
    $('demo').hidden = ready;
    $('hint').hidden = false;
    if (ready) {
      prompt();
      buttonFor(orders[0]).classList.add('marked');
      $('tip').textContent = '먹이를 고르고 친구를 눌러 줘!';
    } else showMenu();
  }
  function showMenu() {
    clearDemo();
    document.querySelectorAll('.animal.target').forEach((el) => el.classList.remove('target'));
    ready = false;
    reset();
    demoIndex = index;
    $('demo').hidden = false;
    $('demo').textContent = '한 짝씩';
    const list = cards.filter((c) => orders.indexOf(c.i) >= index);
    const arrow = stars() ? '' : rule.mode === 'reverse' ? '←' : '→';
    $('mission').innerHTML = list
      .map(({ i, rank }) => {
        const L = levels[i];
        return `<span role="img" data-order="${i}" aria-label="${L.name} ${L.foodName}${stars() ? ' 별 ' + rank + '개' : ''}">
      ${World.face(i)}${World.pic(L.food)}${stars() ? '<em>' + '★'.repeat(rank) + '</em>' : ''}</span>`;
      })
      .join(arrow);
    $('hint').textContent = '기억했어 ▶';
    const words = list.map(
      ({ i, rank }) => levels[i].name + '에게 ' + levels[i].foodName + (stars() ? ', 별 ' + rank + '개' : ''),
    );
    $('tip').textContent = rule.cue;
    Garden.speak(words.join('. ') + '. ' + rule.cue);
  }
  function question() {
    reset();
    if (!ready) clearDemo();
    ready = true;
    $('demo').hidden = true;
    if (stage < 3 && Garden.easy) prompt();
    else {
      $('mission').innerHTML = '<b>' + rule.title + ' · ' + (index + 1) + '번째 친구와 먹이는?</b>';
      $('hint').textContent = '주문 보기';
      say(index ? '다음 친구는 누구일까?' : rule.cue);
    }
  }
  $('demo').onclick = () => {
    if (ready || ended) return;
    demonstrate(demoIndex);
    demoIndex = demoIndex + 1 === orders.length ? index : demoIndex + 1;
    $('demo').textContent = demoIndex === index ? '또 보기' : '다음 짝';
  };
  $('hint').onclick = () => {
    if (ended) return;
    if (!ready) question();
    else if (stage >= 3 || (!Garden.easy && stage)) {
      assisted = true;
      save();
      showMenu();
    } else hint();
  };
  function select(f) {
    if (ended) return;
    if (!ready) {
      say('순서를 보고 기억했어 버튼을 눌러 줘!');
      return;
    }
    picked = f;
    window.soeunAudio.play('pick');
    document
      .querySelectorAll('.food')
      .forEach((el) => el.setAttribute('aria-pressed', String(el.dataset.food === picked)));
    $('tip').textContent = foodNames[f] + '! 어떤 친구에게 줄까?';
  }
  function markFed(el) {
    el.classList.remove('target', 'marked');
    el.disabled = true;
    el.classList.add('fed');
    el.querySelector('span').textContent = '고마워!';
  }
  function feed(el, drop) {
    if (ended) return;
    if (!ready || !picked) {
      say(ready ? '먹이를 먼저 골라 줘!' : '주문을 보고 기억했어 버튼을 눌러 줘!');
      return;
    }
    const L = current(),
      i = Number(el.dataset.i);
    if (orders[index] !== i || L.food !== picked) {
      assisted = true;
      save();
      window.soeunAudio.play('wrong');
      reset();
      if (++misses >= 2) hint();
      else say(orders[index] !== i ? '다음 차례인 친구를 찾아보자!' : '먹이가 달라. 다시 골라 줘!');
      return;
    }
    clearDemo();
    if (!drop) World.flight(trayFor(i), el.querySelector('.pal'), World.pic(picked));
    else World.pop(el);
    World.pulse();
    reset();
    markFed(el);
    if (!Garden.reduce.matches) {
      el.classList.add('bite');
      setTimeout(() => el.classList.remove('bite'), 950);
    }
    World.pop(el.querySelector('.pal'));
    misses = 0;
    if (++index < orders.length) {
      save();
      window.soeunAudio.play('eat');
      question();
      return;
    }
    ready = false;
    ended = true;
    Garden.save(draftKey(), '');
    streak = assisted ? 0 : streak + 1;
    window.soeunAudio.play('delivered');
    LifePath.complete('animals', stage + 1);
    Garden.award();
    $('winAnimal').innerHTML = orders.map(pal).join('');
    const done = LifePath.total('animals') === levels.length;
    goal = done ? (stage + 1) % levels.length : LifePath.resume('animals') - 1;
    $('next').textContent = goal + 1 + '단계 ' + levels[goal].name + ' ▶';
    $('finishTitle').textContent = done ? '소풍 18곳을 모두 마쳤어!' : '도시락을 다 나눴어!';
    $('winText').textContent =
      streak >= 2
        ? '혼자 연속 성공! 다음 도전도 해 볼까?'
        : assisted
          ? '함께 해냈어! 같은 소풍을 또 해 볼까?'
          : '친구들이 맛있게 먹었어!';
    $('hint').hidden = true;
    setTimeout(
      () => {
        $('win').classList.add('show');
        document.querySelector('main').inert = true;
        $('next').focus({ preventScroll: true });
        Garden.speak($('winText').textContent);
      },
      Garden.reduce.matches ? 0 : 940,
    );
  }
  $('foods').onclick = (e) => {
    const el = e.target.closest('.food');
    if (el && e.detail === 0) select(el.dataset.food);
  };
  $('foods').onpointerdown = (e) => {
    const b = e.target.closest('.food');
    if (!b || drag !== null || !e.isPrimary || e.button !== 0) return;
    select(b.dataset.food);
    if (!ready) return;
    look(e.clientX, e.clientY);
    drag = e.pointerId;
    b.setPointerCapture(drag);
    $('ghost').innerHTML = World.pic(picked);
  };
  $('foods').onpointermove = (e) => {
    if (e.pointerId !== drag) return;
    look(e.clientX, e.clientY);
    $('ghost').hidden = false;
    Object.assign($('ghost').style, { left: e.clientX + 'px', top: e.clientY + 'px' });
  };
  function cancelChoice() {
    reset();
    if (ready) $('tip').textContent = '먹이를 다시 골라 줘!';
  }
  $('foods').onpointerup = (e) => {
    if (e.pointerId !== drag) return;
    drag = null;
    $('ghost').hidden = true;
    const el = document.elementFromPoint(e.clientX, e.clientY)?.closest('.animal:not(:disabled)');
    if (el) feed(el, true);
    else if (!document.elementFromPoint(e.clientX, e.clientY)?.closest('.food')) cancelChoice();
  };
  $('foods').onpointercancel = $('foods').onlostpointercapture = (e) => {
    if (drag === e.pointerId) cancelChoice();
  };
  $('animals').onpointermove = (e) => {
    if (picked) look(e.clientX, e.clientY);
  };
  $('animals').onpointerleave = relax;
  $('animals').onclick = (e) => {
    const el = e.target.closest('.animal:not(:disabled)');
    if (el) feed(el);
  };
  $('next').onclick = () => {
    stage = goal;
    start();
  };
  $('again').onclick = () => {
    streak = 0;
    start(true);
  };
  Garden.begin('animals', start);
})();
