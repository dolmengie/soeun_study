(() => {
  const $ = (id) => document.getElementById(id);
  const { route, steps, complete } = OrchardPath;
  const fruits = ['🍎', '🍇', '🍊', '🍓', '🍋', '🫐'];
  // Total, signed difference (rabbit minus bear), initial rabbit count.
  const puzzles = [
    [4, 0, 3],
    [6, 0, 1],
    [8, 0, 6],
    [5, 1, 1],
    [7, -1, 5],
    [8, 2, 2],
  ];
  const names = ['토끼', '곰'];
  let round = Number(new URLSearchParams(location.search).get('round'));
  if (!Number.isInteger(round) || round < 1 || round > puzzles.length) round = 1;
  let initial,
    total,
    difference,
    left,
    fruit,
    order,
    solved,
    moves,
    misses,
    helped,
    streak = 0;
  const sound = (key) => window.soeunAudio.play(key);
  function say(text, voice = true) {
    $('response').textContent = text;
    if (voice) Garden.speak(text);
  }
  function navigate() {
    $('stops').innerHTML =
      '<a href="' +
      route(0) +
      '">세기</a>' +
      puzzles
        .map((_, i) => {
          const n = i + 1,
            part = i < 3 ? 1 : 2;
          return (
            '<a href="' +
            route(n) +
            '" aria-label="' +
            steps[part].name +
            ' ' +
            ((i % 3) + 1) +
            '번째 주문" ' +
            (n === round ? 'aria-current="step"' : '') +
            '>' +
            (OrchardPath.done(n) ? '★' : n) +
            '</a>'
          );
        })
        .join('');
  }
  function paint() {
    for (const [i, n] of [left, total - left].entries()) {
      const side = $('side' + i);
      side.querySelector('.quantity').textContent = n + '개';
      const b = side.querySelector('button');
      b.disabled = solved || n === 0;
      b.setAttribute('aria-label', names[i] + ' 과일 ' + n + '개, ' + names[1 - i] + '에게 하나 주기');
      b.querySelector('.goods').innerHTML = World.pic(fruit).repeat(n);
      side.classList.remove('hint');
    }
    $('send').disabled = !moves;
  }
  function settle() {
    document.querySelectorAll('.flight').forEach((el) => {
      el.getAnimations().forEach((a) => a.cancel());
      el.remove();
    });
    document
      .querySelectorAll('.goods .model')
      .forEach((el) => el.getAnimations().forEach((a) => a.finish()));
  }
  function start(retry = false) {
    settle();
    if (!retry) {
      [total, difference, left] = puzzles[round - 1];
      // Mirror the same problems on replays without changing their difficulty.
      if (OrchardPath.done(round) && Math.random() < 0.5) {
        difference = -difference;
        left = total - left;
      }
      initial = left;
    }
    left = initial;
    solved = helped = false;
    moves = misses = 0;
    fruit = fruits[round - 1];
    order =
      difference === 0
        ? '둘이 똑같이 나눠 줘!'
        : (difference > 0 ? '토끼가 곰보다 ' : '곰이 토끼보다 ') + Math.abs(difference) + '개 더 많게!';
    $('orderText').textContent = order;
    $('order').setAttribute('aria-label', '주문 듣기. ' + order);
    $('players').innerHTML = names
      .map(
        (name, i) =>
          '<div class="friend" id="side' +
          i +
          '"><img class="animal" alt="' +
          name +
          '" src="assets/orchard/' +
          (i ? 'bear' : 'bunny') +
          '.webp"><button type="button" class="basket"><span class="goods"></span><span class="crate"><span>' +
          name +
          ' <b class="quantity"></b></span></span><span class="direction">' +
          (i ? '← 토끼에게 하나' : '곰에게 하나 →') +
          '</span></button></div>',
      )
      .join('');
    document.querySelectorAll('.basket').forEach((b, i) => (b.onclick = () => move(i)));
    for (const id of ['reset', 'clue', 'send']) $(id).hidden = false;
    $('nextRound').hidden = true;
    document.body.classList.remove('won');
    if (!OrchardPath.done(round)) Garden.save('market.resume', String(round));
    navigate();
    paint();
    say('과일 ' + total + '개 · 상자를 누르면 하나씩 옮겨져!', false);
    Garden.speak(order);
  }
  function move(i) {
    if (solved || !(i ? total - left : left)) return;
    settle();
    const source = $('side' + i)
      .querySelector('.goods')
      .lastElementChild.getBoundingClientRect();
    const dest = $('side' + (1 - i));
    left += i ? 1 : -1;
    moves++;
    paint();
    const item = dest.querySelector('.goods').lastElementChild;
    World.flight(source, item, World.pic(fruit));
    if (!Garden.reduce.matches)
      item.animate([{ opacity: 0 }, { opacity: 0, offset: 0.72 }, { opacity: 1 }], { duration: 460 });
    World.pop(dest.querySelector('img'));
    sound('passFruit');
    say('토끼 ' + left + '개 · 곰 ' + (total - left) + '개', false);
  }
  function hint() {
    helped = true;
    const delta = left * 2 - total - difference;
    if (delta === 0) {
      say('주문과 같아 보여! 배달해 볼까?');
      return;
    }
    const from = delta > 0 ? 0 : 1;
    const side = $('side' + from);
    side.classList.add('hint');
    World.pop(side.querySelector('.basket'));
    say(names[from] + ' 상자에서 하나 옮기고 다시 세어 봐.');
  }
  function check() {
    if (solved || !moves) return;
    settle();
    if (left * 2 - total !== difference) {
      sound('wrong');
      moves = 0;
      misses++;
      streak = 0;
      $('send').disabled = true;
      if (misses >= 2) hint();
      else
        say(
          left === total - left
            ? '지금은 똑같아. 주문을 다시 들어 봐!'
            : names[left > total - left ? 0 : 1] +
                ' 쪽이 ' +
                Math.abs(left * 2 - total) +
                '개 더 많아. 다시 해 보자!',
        );
      return;
    }
    solved = true;
    streak = helped || misses ? 0 : streak + 1;
    complete(round);
    Garden.award();
    navigate();
    sound('delivered');
    document.body.classList.add('won');
    for (const b of document.querySelectorAll('.basket')) b.disabled = true;
    for (const id of ['reset', 'clue', 'send']) $(id).hidden = true;
    $('nextRound').hidden = false;
    $('nextRound').textContent =
      round === 6 ? '모험 지도로　▶' : round === 3 ? '주문에 도전!　▶' : '다음 주문　▶';
    say(
      '토끼 ' +
        left +
        '개, 곰 ' +
        (total - left) +
        '개! ' +
        (difference === 0
          ? '똑같이 나눴어!'
          : names[difference > 0 ? 0 : 1] + ' 쪽이 ' + Math.abs(difference) + '개 더 많아!'),
    );
    if (streak >= 2 && round < 3) $('nextRound').textContent = '한 번 더 나눠 볼까?　▶';
    if (!Garden.reduce.matches)
      document
        .querySelectorAll('.animal')
        .forEach((img, i) => (img.src = 'assets/orchard/' + (i ? 'bear' : 'bunny') + '-cheer.webp'));
  }
  $('clue').onclick = hint;
  $('send').onclick = check;
  $('order').onclick = () => Garden.speak(order, 'ko-KR', true);
  $('reset').onclick = () => {
    streak = 0;
    start(true);
    helped = true;
  };
  $('nextRound').onclick = () => {
    if (!solved) return;
    if (round === 6) {
      location.href = 'index.html#journey';
      return;
    }
    round++;
    history.replaceState(null, '', route(round));
    start();
  };
  Garden.begin('number', start, {
    name: '숲속 과일 가게',
    one: '상자를 누르면 과일이 하나 건너가.',
    two: '주문대로 나누고 배달해 봐!',
    from: World.pic('🍎') + World.pic('🍎'),
    to: World.pic('🍎') + ' | ' + World.pic('🍎'),
    image: 'assets/orchard/bunny.webp',
  });
})();
