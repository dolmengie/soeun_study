(() => {
  const el = (id) => document.getElementById(id);
  const friends = ['토끼', '고양이', '곰'],
    gifts = ['사과', '당근', '딸기'];
  const pictures = { 토끼: '🐰', 고양이: '🐱', 곰: '🐻', 사과: '🍎', 당근: '🥕', 딸기: '🍓' };
  const picture = (word) => World.pic(pictures[word]);
  const roles = ['누가', '무엇을', '누구에게'];
  const questions = ['누가 보냈을까?', '무슨 선물일까?', '누가 받았을까?'];
  const question = () =>
    step ? questions[active] : ['보낼 친구를 골라 줘!', '선물을 골라 줘!', '받을 친구를 골라 줘!'][active];
  let advanceAt = 0;
  const subject = (word) => word + (word === '곰' ? '이' : '가');
  const object = (word) => word + (word === '당근' ? '을' : '를');
  const sentence = ([from, gift, to]) => subject(from) + ' ' + to + '에게 ' + object(gift) + ' 줬어!';
  // Slots always read left to right. Later clues tell the event from the other side.
  const letters = [
    { answer: ['토끼', '사과', '곰'], blanks: [1] },
    { answer: ['곰', '당근', '고양이'], blanks: [2] },
    { answer: ['고양이', '딸기', '토끼'], blanks: [1, 2] },
    { answer: ['곰', '사과', '토끼'], blanks: [0, 2], reverse: true },
    { answer: ['토끼', '당근', '고양이'], blanks: [0, 1, 2], reverse: true },
    { answer: ['고양이', '딸기', '곰'], blanks: [0, 1, 2], reply: true },
  ];
  const query = new URLSearchParams(location.search).get('step');
  let step = query === 'free' ? 0 : StoryPath.valid(Number(query)) ? Number(query) : StoryPath.resume();
  let slots,
    active,
    mistakes,
    assisted,
    won,
    next,
    streak = 0;
  const current = () => letters[step - 1];
  const editable = (i) => !step || current().blanks.includes(i);
  function clue() {
    if (!step) return '친구 둘과 선물을 골라 이야기를 지어 봐!';
    const { answer, reverse, reply } = current();
    const [a, g, b] = answer;
    if (reply) return '곰이 고양이에게 사과를 줬어. 이번엔 고양이가 딸기로 답장해!';
    if (reverse) return subject(b) + ' ' + a + '에게서 ' + object(g) + ' 받았어.';
    return sentence(answer);
  }
  function showClue() {
    el('clue').textContent = clue();
    let route = '';
    if (step) {
      const {
        answer: [a, g, b],
        reverse,
        reply,
      } = current();
      if (reply)
        route =
          picture(b) +
          ' → ' +
          picture('사과') +
          ' → ' +
          picture(a) +
          ' <svg width="1em" height="1em" viewBox="0 0 24 24" aria-hidden="true"><path d="M18 3v7q0 5-5 5H4m6-6-6 6 6 6" fill="none" stroke="currentColor" stroke-width="3"/></svg> ' +
          picture(g);
      else if (reverse) route = picture(b) + ' ← ' + picture(g) + ' ← ' + picture(a);
      else route = picture(a) + ' → ' + picture(g) + ' → ' + picture(b);
    }
    el('route').innerHTML = route;
    el('route').style.visibility = 'visible';
  }
  function prompt(text, voice = text) {
    el('prompt').textContent = text;
    if (voice) Garden.speak(voice);
  }
  function nav() {
    el('letters').innerHTML = [...StoryPath.names, '자유']
      .map((name, i) => {
        const n = (i + 1) % 7,
          done = n && StoryPath.done(n);
        return `<button data-step="${n}" aria-label="${n ? n + '단계 ' : ''}${name}${done ? ' 완료' : ''}" aria-current="${step === n}">${n || name}${done ? '★' : ''}</button>`;
      })
      .join('');
  }
  const draftKey = () => 'story.draft.' + step;
  function restore() {
    const draft = Garden.read(draftKey());
    if (!draft) return;
    const [a, g, b, help] = draft.split('|');
    const choices = [a, g, b];
    if ((a && a === b) || choices.some((v, i) => v && !(i === 1 ? gifts : friends).includes(v))) return;
    if (choices.some((v, i) => !editable(i) && v !== slots[i])) return;
    slots = choices.map((v) => v || null);
    assisted = help === '1';
  }
  function draw() {
    Garden.save(draftKey(), won ? '' : [...slots, assisted || mistakes ? '1' : '0'].join('|'));
    el('slots').innerHTML = slots
      .map(
        (word, i) =>
          `<button data-slot="${i}" aria-pressed="${active === i && !won}" ${won || !editable(i) ? 'disabled' : ''}>
        <b>${word ? picture(word) : '?'}</b>${roles[i]}${word ? '<span class="sr"> ' + word + '</span>' : ''}</button>`,
      )
      .join('<i aria-hidden="true">→</i>');
    const options = active === 1 ? gifts : friends;
    el('choices').innerHTML = won
      ? ''
      : options.map((word) => `<button data-pick="${word}">${picture(word)}${word}</button>`).join('');
    el('send').disabled = !won && slots.includes(null);
    el('send').textContent = !won ? '보내기 ▶' : next ? '다음 편지 ▶' : step ? '자유 놀이' : '또 만들기';
    el('hint').textContent = won ? '다시 하기' : step ? '도와줘' : '처음부터';
    el('listen').textContent = won ? '내 이야기' : step >= 5 ? '다시 보기' : '다시 듣기';
    el('puppy').style.backgroundPosition = '50% center';
  }
  function start(n, reset = false) {
    document.querySelectorAll('.flight').forEach((item) => item.remove());
    step = n;
    won = assisted = false;
    mistakes = 0;
    slots = step ? current().answer.map((v, i) => (editable(i) ? null : v)) : [null, null, null];
    if (!reset) restore();
    active = slots.includes(null) ? slots.indexOf(null) : slots.findIndex((_, i) => editable(i));
    if (step) Garden.save('story.next', String(step));
    history.replaceState(null, '', '?step=' + (step || 'free'));
    nav();
    showClue();
    draw();
    const ask = slots.includes(null) ? question() : '편지를 보낼까?';
    prompt(ask, clue() + ' ' + ask);
  }
  el('letters').onclick = (e) => {
    const b = e.target.closest('button');
    if (b) {
      streak = 0;
      start(Number(b.dataset.step));
    }
  };
  el('slots').onclick = (e) => {
    const b = e.target.closest('button:enabled');
    if (!b || won) return;
    active = Number(b.dataset.slot);
    draw();
    prompt(question());
  };
  function look(e) {
    if (Garden.reduce.matches || won) return;
    const box = el('choices').getBoundingClientRect();
    const pose = Math.max(0, Math.min(8, Math.round(((e.clientX - box.left) / box.width) * 8)));
    el('puppy').style.backgroundPosition = pose * 12.5 + '% center';
  }
  el('choices').onpointermove = el('choices').onpointerdown = look;
  el('choices').onclick = (e) => {
    const b = e.target.closest('[data-pick]');
    if (!b || won) return;
    const word = b.dataset.pick,
      i = active,
      rect = b.getBoundingClientRect();
    if (i !== 1 && word === slots[2 - i]) {
      prompt('다른 친구에게 보내 보자!');
      return;
    }
    // Fold the picture strip on the two memory challenges. The child controls replay.
    if (step >= 5) el('route').style.visibility = 'hidden';
    slots[i] = word;
    if (slots.includes(null)) active = slots.indexOf(null);
    draw();
    look(e);
    World.flight(rect, el('slots').children[i * 2], picture(word));
    soeunAudio.play('pick');
    const followUp = slots.includes(null) ? question() : '편지를 보낼까?';
    prompt(followUp, word + '. ' + followUp);
  };
  function correctBlanks() {
    // Clear both ends of a swapped pair so the suggested animal is available.
    slots = slots.map((word, i) => (word === current().answer[i] ? word : null));
    if (slots.includes(null)) active = slots.indexOf(null);
    draw();
  }
  function hint() {
    assisted = true;
    showClue();
    correctBlanks();
    const word = current().answer[active];
    const button = el('choices').querySelector('[data-pick="' + word + '"]');
    button.classList.add('guide');
    World.pop(button);
    prompt(question() + ' ' + word + '!', sentence(current().answer) + ' ' + question() + ' ' + word + '!');
  }
  el('hint').onclick = () => {
    if (won || !step) {
      streak = 0;
      start(step, true);
    } else hint();
  };
  el('listen').onclick = () => {
    if (!won) showClue();
    Garden.speak(won ? sentence(slots) : clue());
  };
  el('send').onclick = () => {
    if (won) {
      if (performance.now() >= advanceAt) start(next || 0);
      return;
    }
    if (slots.includes(null)) return;
    const miss = step ? slots.findIndex((v, i) => v !== current().answer[i]) : -1;
    if (miss !== -1) {
      mistakes++;
      streak = 0;
      correctBlanks();
      soeunAudio.play('wrong');
      if (mistakes >= 2) hint();
      else prompt('다시 해 보자! ' + question(), clue() + ' ' + question());
      return;
    }
    won = true;
    advanceAt = performance.now() + 480;
    next = step && StoryPath.finish(step);
    if (step) {
      streak = assisted || mistakes ? 0 : streak + 1;
      history.replaceState(null, '', '?step=' + (next || 'free'));
      Garden.award();
    }
    nav();
    draw();
    el('route').style.visibility = 'visible';
    el('clue').textContent = sentence(slots);
    el('route').innerHTML = slots.map(picture).join(' → ');
    World.pop(el('puppy'));
    if (!Garden.reduce.matches) {
      const gift = el('route').querySelector('.food-model');
      gift.animate(
        [
          { transform: 'translateX(-185%) scale(.6)' },
          { transform: 'translateX(150%) scale(.9)', offset: 0.65 },
          { transform: 'none' },
        ],
        { duration: 720, easing: 'ease-in-out' },
      );
    }
    soeunAudio.play('delivered');
    const praise =
      next && streak >= 2 ? '혼자 해냈어! 다음 편지도 해 볼까?' : step ? '★ 배달 성공!' : '내 이야기 완성!';
    prompt(praise, sentence(slots) + ' ' + praise);
  };
  Garden.begin(
    'story',
    () => start(step),
    undefined,
    () => [
      step ? '화살표가 가리키는 친구가 선물을 받아.' : '친구 둘과 선물을 골라 봐.',
      '빈칸을 채우고 보내기를 눌러 줘!',
    ],
  );
})();
