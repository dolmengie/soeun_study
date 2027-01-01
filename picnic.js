(() => {
  'use strict';
  const levels = [
    { animal: '🐰', name: '토끼', food: '🥕', foodName: '당근', others: ['🥬', '🍎', '🌽'], count: 7 },
    { animal: '🐵', name: '원숭이', food: '🍌', foodName: '바나나', others: ['🥕', '🍇', '🍉'], count: 10 },
    { animal: '🐘', name: '코끼리', food: '🍃', foodName: '나뭇잎', others: ['🍌', '🥕', '🍎'], count: 13 },
    { animal: '🐼', name: '판다', food: '🎋', foodName: '대나무', others: ['🍎', '🍌', '🥕'], count: 16 },
    { animal: '🦒', name: '기린', food: '🍃', foodName: '나뭇잎', others: ['🍉', '🥕', '🍌'], count: 19 },
    { animal: '🐧', name: '펭귄', food: '🐟', foodName: '물고기', others: ['🥕', '🍎', '🍌'], count: 22 },
    { animal: '🐶', name: '강아지', food: '🦴', foodName: '뼈다귀', others: ['🍌', '🥕', '🍇'], count: 10 },
    { animal: '🐱', name: '고양이', food: '🐟', foodName: '물고기', others: ['🌽', '🍎', '🥬'], count: 12 },
    { animal: '🐻', name: '곰', food: '🍯', foodName: '꿀', others: ['🥕', '🍉', '🍇'], count: 14 },
    { animal: '🐮', name: '소', food: '🌾', foodName: '건초', others: ['🐟', '🍌', '🍎'], count: 16 },
    { animal: '🐔', name: '닭', food: '🌽', foodName: '옥수수', others: ['🍯', '🥕', '🍇'], count: 18 },
    { animal: '🐢', name: '거북이', food: '🥬', foodName: '상추', others: ['🦴', '🍌', '🍉'], count: 20 },
    { animal: '🐿️', name: '다람쥐', food: '🌰', foodName: '도토리', others: ['🐟', '🌽', '🍎'], count: 22 },
    { animal: '🦁', name: '사자', food: '🥩', foodName: '고기', others: ['🍃', '🍯', '🥕'], count: 14 },
    { animal: '🦓', name: '얼룩말', food: '🍃', foodName: '나뭇잎', others: ['🥩', '🍌', '🌰'], count: 16 },
    { animal: '🦛', name: '하마', food: '🪷', foodName: '연꽃', others: ['🌰', '🍯', '🐟'], count: 18 },
    {
      animal: '🦜',
      name: '앵무새',
      food: '🌻',
      foodName: '해바라기씨',
      others: ['🥩', '🥬', '🍉'],
      count: 20,
    },
    { animal: '🐪', name: '낙타', food: '🌵', foodName: '선인장', others: ['🐟', '🍯', '🌽'], count: 22 },
  ];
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
  let stage = LifePath.initial('animals')-1,
    orders,
    index,
    drag,
    picked,
    ready,
    misses;
  const current = () => levels[orders[index]];
  function reset() {
    drag = null;
    picked = null;
    $('ghost').hidden = true;
    document.querySelectorAll('.food').forEach((el) => el.setAttribute('aria-pressed', 'false'));
  }
  function prompt() {
    const i = orders[index],
      L = current();
    $('mission').innerHTML =
      '<span>' +
      (index + 1) +
      ' / ' +
      orders.length +
      '</span><b>' +
      L.name +
      '에게 ' +
      L.foodName +
      ' 주기</b>';
    $('hint').textContent = stage >= 3 || (!Garden.easy && stage) ? '주문 보기' : '다시 듣기';
    document
      .querySelectorAll('.animal')
      .forEach((el) => el.classList.toggle('target', Number(el.dataset.i) === i));
    say(L.name + '에게 ' + L.foodName + ' 선물하기!');
  }
  function hint() {
    if (!ready) return;
    prompt();
    document.querySelector('.animal.target').classList.add('marked');
  }
  function start() {
    LifePath.enter('animals',stage+1);
    reset();
    index = 0;
    misses = 0;
    $('win').classList.remove('show');
    $('stage').textContent = stage + 1 + '단계';
    const first = stage % levels.length;
    const others = shuffled(levels.map((_, i) => i).filter((i) => i !== first));
    const n = stage === 0 ? 1 : stage < 4 && Garden.easy ? 2 : 3;
    orders = [first];
    for (const i of others) {
      if (orders.length >= n) break;
      if (
        !orders.some((j) => levels[j].foodName === levels[i].foodName || levels[j].food === levels[i].food)
      )
        orders.push(i);
    }
    const group = shuffled([...orders, ...others.filter((i) => !orders.includes(i)).slice(0, 6 - n)]);
    $('animals').innerHTML = group
      .map(
        (i) =>
          '<button class="animal" data-i="' +
          i +
          '" aria-label="' +
          levels[i].name +
          '">' +
          pal(i) +
          '<span>' +
          levels[i].name +
          '</span></button>',
      )
      .join('');
    const food = orders.map((i) => levels[i].food);
    for (const f of [...levels[first].others, '🍎', '🍌', '🍇', '🥕']) {
      if (food.length === 4) break;
      if (!food.includes(f)) food.push(f);
    }
    $('foods').innerHTML = shuffled(food)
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
    ready = n === 1;
    $('hint').hidden = false;
    if (ready) {
      hint();
      $('tip').textContent = '먹이를 고르고 친구를 눌러 줘!';
    } else showMenu();
  }
  function showMenu() {
    document.querySelectorAll('.animal').forEach((e) => e.classList.remove('marked'));
    ready = false;
    reset();
    const list = orders.slice(index);
    $('mission').innerHTML = list
      .map(
        (i) =>
          '<span role="img" aria-label="' +
          levels[i].name +
          ' ' +
          levels[i].foodName +
          '">' +
          World.face(i) +
          World.pic(levels[i].food) +
          '</span>',
      )
      .join(' → ');
    $('hint').textContent = '기억했어 ▶';
    say(
      list.map((i) => levels[i].name + '에게 ' + levels[i].foodName).join(', ') + '. 순서대로 나눠 주자!',
    );
  }
  function question() {
    ready = true;
    if (stage < 3 && Garden.easy) prompt();
    else {
      document.querySelectorAll('.animal').forEach((e) => e.classList.remove('marked'));
      $('mission').innerHTML = '<b>' + (index + 1) + '번째 친구와 먹이는?</b>';
      $('hint').textContent = '주문 보기';
      say(index + 1 + '번째 친구와 먹이를 기억해 봐!');
    }
  }
  $('hint').onclick = () => {
    if (!ready) question();
    else if (stage >= 3 || (!Garden.easy && stage)) showMenu();
    else hint();
  };
  function select(f) {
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
  function feed(el) {
    if (!ready || !picked) {
      say(ready ? '먹이를 먼저 골라 줘!' : '주문을 보고 기억했어 버튼을 눌러 줘!');
      return;
    }
    const L = current(),
      i = Number(el.dataset.i);
    if (orders[index] !== i || L.food !== picked) {
      window.soeunAudio.play('wrong');
      reset();
      if (++misses >= 2) hint();
      else say(orders[index] !== i ? '다음 차례인 친구를 찾아보자!' : '먹이가 달라. 다시 골라 줘!');
      return;
    }
    World.flight(document.querySelector('.food[aria-pressed=true]'), el, World.pic(picked));
    reset();
    el.classList.remove('target', 'marked');
    el.disabled = true;
    el.classList.add('fed');
    el.querySelector('span').textContent = '고마워!';
    if (!Garden.reduce.matches) {
      el.classList.add('bite');
      setTimeout(() => el.classList.remove('bite'), 950);
    }
    World.pop(el.querySelector('.pal'));
    misses = 0;
    if (++index < orders.length) {
      window.soeunAudio.play('eat');
      question();
      return;
    }
    ready = false;
    window.soeunAudio.play('win');
    LifePath.complete('animals',stage+1);
    Garden.award();
    $('winAnimal').innerHTML = orders.map(pal).join('');
    $('winText').textContent =
      orders.length > 1 ? '친구들 차례를 모두 기억했어!' : L.name + ' 친구가 맛있게 먹었어!';
    $('hint').hidden = true;
    setTimeout(() => $('win').classList.add('show'), Garden.reduce.matches ? 0 : 940);
  }
  $('foods').onclick = (e) => {
    const el = e.target.closest('.food');
    if (el && e.detail === 0) select(el.dataset.food);
  };
  $('foods').onpointerdown = (e) => {
    const b = e.target.closest('.food');
    if (!b || drag) return;
    select(b.dataset.food);
    if (!ready) return;
    drag = e.pointerId;
    b.setPointerCapture(drag);
    $('ghost').innerHTML = World.pic(picked);
  };
  $('foods').onpointermove = (e) => {
    if (e.pointerId !== drag) return;
    $('ghost').hidden = false;
    Object.assign($('ghost').style, { left: e.clientX + 'px', top: e.clientY + 'px' });
  };
  $('foods').onpointerup = (e) => {
    if (e.pointerId !== drag) return;
    drag = null;
    $('ghost').hidden = true;
    const el = document.elementFromPoint(e.clientX, e.clientY)?.closest('.animal:not(:disabled)');
    if (el) feed(el);
  };
  $('foods').onpointercancel = reset;
  $('animals').onclick = (e) => {
    const el = e.target.closest('.animal:not(:disabled)');
    if (el) feed(el);
  };
  $('next').onclick = () => {
    stage=(stage+1)%levels.length;
    start();
  };
  Garden.begin('animals', start);
})();
