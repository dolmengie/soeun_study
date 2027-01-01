// The catalogue drives the home, instructions, family prompts and sticker collection.
const Garden = (() => {
  const games = {
    writing: [
      '한글·영어 쓰기',
      '말놀이',
      '의사소통',
      '그림을 눌러 들어 봐.',
      '손가락으로 글자를 써 봐!',
      '🐱',
      '고양이',
      '이 말로 우리만의 짧은 이야기를 지어 볼까?',
    ],
    drawing: [
      '그림 그리기',
      '표현',
      '예술경험',
      '마음에 드는 색을 골라.',
      '선을 따라 그리거나 꾸며 봐!',
      '🎨',
      '🏠',
      '그림에 어떤 이름을 붙이고 싶어?',
    ],
    rabbit: [
      '토끼 잡기',
      '몸놀이',
      '신체운동·건강',
      '긴 귀 토끼가 쏙 올라오면',
      '손가락으로 살짝 톡!',
      '🐇',
      '🥕',
      '토끼처럼 두 발을 모으고 뛰어 볼까?',
    ],
    spot: [
      '틀린 그림 찾기',
      '생각',
      '자연탐구',
      '두 그림을 살펴봐.',
      '다른 곳을 하나씩 톡!',
      '🌷',
      '🌻',
      '어떤 모양이나 색이 달라졌어?',
    ],
    number: [
      '숫자 세기',
      '생각',
      '자연탐구',
      '하나씩 누르며 세어 봐.',
      '숫자를 고르거나 써 봐!',
      '🍎🍎',
      '2',
      '같은 수만큼 박수를 쳐 줄래?',
    ],
    cooking: [
      '요리하기',
      '함께',
      '사회관계',
      '주문표를 보고 재료를 기억해.',
      '재료를 눌러 냄비에 쏙!',
      '🥕',
      '🍲',
      '누구와 나눠 먹을까? 서로 한 가지씩 담아 보자.',
    ],
    memory: [
      '그림 짝맞추기',
      '생각',
      '자연탐구',
      '그림 자리를 기억해.',
      '같은 그림 두 장을 찾아봐!',
      '🐻',
      '🐻',
      '한 장씩 번갈아 뒤집어 볼까?',
    ],
    poop: [
      '응아 치우기',
      '몸놀이',
      '신체운동·건강',
      '친구가 앉은 곳을 기억해.',
      '차례대로 물을 내리고 손을 씻자!',
      '🧒',
      '🚽',
      '화장실에 다녀온 뒤에는 무엇을 할까?',
    ],
    brush: [
      '동물 양치하기',
      '몸놀이',
      '신체운동·건강',
      '치약을 누르고 갈색 이를 톡!',
      '거품을 한 번 더 눌러 헹궈 줘.',
      '🪥',
      '🦷',
      '칫솔을 잡는 흉내를 내며 함께 닦아 보자.',
    ],
    tree: [
      '나무 심기',
      '생각',
      '자연탐구',
      '씨앗을 누르고 같은 자리를 톡!',
      '물, 거름, 햇빛을 차례로 줘.',
      '🌱',
      '🌳',
      '우리 동네 나무는 지난번과 어떻게 달라졌지?',
    ],
    animals: [
      '동물 먹이 주기',
      '함께',
      '사회관계',
      '좋아하는 먹이를 골라.',
      '먹이를 고른 뒤 친구를 눌러 줘!',
      '🥕',
      '🐰',
      '배고픈 친구가 뭐라고 말할까? 목소리를 내 보자.',
    ],
    pattern: [
      '규칙 기차',
      '생각',
      '자연탐구',
      '같은 순서로 반복돼.',
      '빈 칸에 올 과일을 골라 봐!',
      '🍎🍇🍎',
      '🍇',
      '우리도 손뼉과 발 구르기로 규칙을 만들어 볼까?',
    ],
    echo: [
      '달빛 악단', '표현', '예술경험',
      '펭귄이 북을 치는 걸 보고 따라 해.', '달이 뜨면 쉼을 눌러 줘!',
      '쿵', '톡', '한 명은 무릎을 두드리고 한 명은 손뼉으로 대답해 볼까?',
    ],
    story: [
      '이야기 우체국', '말놀이', '의사소통',
      '편지를 보고 빈칸에 그림을 넣어 봐.', '다 채우면 보내기를 눌러 줘!',
      '누가', '누구에게', '곰이 토끼에게 사과를 줬어. 토끼가 주인공이면 어떻게 말할까?',
    ],
    car: [
      '자동차 운전',
      '몸놀이',
      '신체운동·건강',
      '빈 길을 손가락으로 짚어 봐.',
      '다른 차를 피해 별을 모아 봐!',
      '🚗',
      '🏁',
      '길을 건너기 전에 어디를 살펴봐야 할까?',
    ],
  };
  const ids = Object.keys(games);
  const url = (id) =>
    ['tree', 'animals', 'car', 'pattern', 'echo', 'story'].includes(id) ? id + '.html' : 'play.html?game=' + id;
  const cache = new Map();
  let persistent = true;
  function read(key) {
    if (!persistent && cache.has(key)) return cache.get(key);
    try {
      return localStorage.getItem('garden.' + key);
    } catch {
      persistent = false;
      return cache.get(key);
    }
  }
  function save(key, value) {
    cache.set(key, value);
    try {
      localStorage.setItem('garden.' + key, value);
    } catch {
      persistent = false;
    }
  }
  const day = () => new Date().toDateString();
  const reduce = matchMedia('(prefers-reduced-motion: reduce)');
  const art = (id) =>
    '<picture><source media="(prefers-reduced-motion: reduce)" srcset="assets/garden/' +
    id +
    '.webp"><img alt="" src="assets/garden/' +
    id +
    '-motion.webp"></picture>';
  function sound(on) {
    save('sound', on ? 'on' : 'off');
    if (!on) window.speechSynthesis?.cancel();
    if (typeof World !== 'undefined') World.sync();
  }
  function speak(words, lang = 'ko-KR', manual = false) {
    if (read('sound') === 'off' && !manual) return;
    if (!window.speechSynthesis || !window.SpeechSynthesisUtterance) return;
    speechSynthesis.cancel();
    const message = new SpeechSynthesisUtterance(words);
    message.lang = lang;
    message.rate = 0.88;
    if (typeof World !== 'undefined') World.duck(message);
    speechSynthesis.speak(message);
  }
  window.addEventListener('pagehide', () => window.speechSynthesis?.cancel());
  document.addEventListener('visibilitychange', () => {
    if (document.hidden) window.speechSynthesis?.cancel();
  });
  const easy = read('level') !== 'challenge';
  let current, timer;
  function award() {
    if (!current) return;
    World.pulse();
    const first = !read(current);
    save(current, day());
    let toast = document.getElementById('gardenReward');
    if (!toast) {
      toast = document.createElement('div');
      toast.id = 'gardenReward';
      toast.setAttribute('role', 'status');
      document.body.append(toast);
    }
    toast.innerHTML =
      art(current) + '<span>' + (first ? '내 스티커가 생겼어!' : '한 번 더 해냈어!') + '</span>';
    toast.hidden = false;
    clearTimeout(timer);
    timer = setTimeout(() => (toast.hidden = true), 2200);
  }
  function begin(id, launch, lesson, tips) {
    current = id;
    document.body.dataset.game = id;
    const [title, , , first, second, start, end] = games[id];
    const {
      name,
      one: line1,
      two: line2,
      from,
      to,
    } = lesson || {
      name: title,
      one: first,
      two: second,
      from: start,
      to: end,
    };
    const instructions = () => tips?.() || (typeof LifePath !== 'undefined' && LifePath.tips(id)) || [line1, line2];
    const [one, two] = instructions();
    const figure = lesson?.image ? '<img src="' + lesson.image + '" alt="">' : art(id);
    const guide = document.createElement('dialog');
    guide.className = 'garden-guide';
    guide.setAttribute('aria-labelledby', 'gardenTitle');
    guide.innerHTML = `<a class="garden-back" href="index.html" aria-label="놀이터로 돌아가기">‹</a>
      <button type="button" class="garden-voice" aria-label="설명 다시 듣기">🔊</button>
      <div class="garden-figure">${figure}</div>
      <div><h2 id="gardenTitle">${name}</h2>
      <div class="garden-demo" aria-hidden="true"><span>${from}</span> → <span>${to}</span></div>
      <p>${one}<br>${two}</p>
      <button class="garden-start" type="button" autofocus>시작하기　▶</button></div>`;
    document.body.append(guide);
    const hint = () => speak(instructions().join(' '), 'ko-KR', true);
    const voice = guide.querySelector('.garden-voice');
    voice.onclick = hint;
    voice.setAttribute('aria-label', '설명 한 번 듣기');
    guide.oncancel = (e) => {
      e.preventDefault();
      location.href = 'index.html';
    };
    guide.querySelector('.garden-start').onclick = () => {
      guide.close();
      guide.remove();
      window.speechSynthesis?.cancel();
      launch();
      World.mount(id);
      // Result sheets cover the original header on small screens.
      const leave = document.createElement('a');
      leave.href = 'index.html';
      leave.id = 'gardenLeave';
      leave.textContent = '⌂ 놀이터';
      leave.setAttribute('aria-label', '놀이를 마치고 놀이터로 돌아가기');
      document.body.append(leave);
      const home = document.querySelector('#soeunHomeButton, .home');
      if (home) {
        home.innerHTML = '⌂ <span>놀이터</span>';
        home.setAttribute('aria-label', '놀이터로 돌아가기');
        const replay = document.createElement('button');
        replay.className = 'garden-help';
        replay.setAttribute('aria-label', '놀이 방법 다시 듣기');
        replay.textContent = '?';
        replay.onclick = () => {
          hint();
          let caption = document.querySelector('.garden-caption');
          if (!caption) {
            caption = document.createElement('div');
            caption.className = 'garden-caption';
            caption.setAttribute('role', 'status');
            document.body.append(caption);
          }
          caption.textContent = instructions().join(' ');
          clearTimeout(caption.timeout);
          caption.timeout = setTimeout(() => caption.remove(), 3800);
        };
        home.after(replay);
      }
    };
    guide.showModal();
  }
  return {
    games,
    ids,
    url,
    read,
    save,
    day,
    easy,
    reduce,
    art,
    sound,
    speak,
    begin,
    award,
    get persistent() {
      return persistent;
    },
  };
})();
