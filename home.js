(() => {
  const { games, ids, url, read, save, day, art, speak } = Garden;
  const el = (id) => document.getElementById(id);
  const selected = (id) => !!read(id);
  const thumb = (id) =>
    `<img src="assets/garden/${id}.webp" alt="" loading="lazy" width="320" height="210">`;
  const colors = [
    '#e0edff',
    '#ffe6ee',
    '#d6f5e5',
    '#ede6ff',
    '#fff1ca',
    '#ffe4d7',
    '#e6e4ff',
    '#ffedce',
    '#d7f4fb',
    '#dff4d0',
    '#ffe3da',
    '#f8e7ff',
    '#dcecff',
  ];
  const featured = 'story';
  let filter = '모두';
  // Mix movement, expression and exploration. Every game remains available.
  function today() {
    const d = new Date();
    const key = Math.floor(Date.UTC(d.getFullYear(), d.getMonth(), d.getDate()) / 86400000);
    return [
      ids.filter((id) => !['생각', '몸놀이'].includes(games[id][1])),
      ids.filter((id) => games[id][1] === '생각'),
      ids.filter((id) => games[id][1] === '몸놀이'),
    ].map((group, i) => group[(key + i) % group.length]);
  }
  function lifeMap() {
    const { ids, games, total, route, resume, done, stages } = LifePath;
    const last = read('life.last');
    const active = ids.includes(last) && total(last) < games[last].max;
    el('life').innerHTML =
      '<div class="life-title"><h2>생활 모험</h2>' +
      (active
        ? '<a id="life-next" href="' +
          route(last) +
          '">' +
          games[last].title +
          ' ' +
          resume(last) +
          '단계 이어 하기 ▶</a>'
        : '<span>그림을 골라 봐!</span>') +
      '</div><div class="life-places">' +
      ids
        .map(
          (id) =>
            '<button data-story="' +
            id +
            '"><img src="assets/' +
            games[id].art +
            '.webp" alt=""><span>' +
            games[id].title +
            '</span><small>' +
            total(id) +
            ' / ' +
            games[id].max +
            '</small></button>',
        )
        .join('') +
      '</div>';
    for (const button of el('life').querySelectorAll('[data-story]')) {
      button.onclick = () => {
        const id = button.dataset.story,
          game = games[id],
          n = resume(id);
        const task = id==='animals' ? game.friends[n-1]+' 소풍 · '+LifePath.picnicRule(n).cue : game.task;
        const message = game.title + '. ' + task;
        open(
          game.title,
          '<div class="life-task"><img src="assets/' +
            game.art +
            '.webp" alt=""><p>' +
            task +
            '</p></div>' +
            '<a class="life-go" href="' +
            route(id) +
            '">' +
            (total(id) === game.max ? '다시 놀기' : n + '단계 시작') +
            ' ▶</a>' +
            '<h3>단계 고르기</h3><div class="life-steps">' +
            stages(id)
              .map(
                (i) =>
                  '<a aria-label="' +
                  i +
                  '단계' + (game.friends ? ' ' + game.friends[i-1] : '') +
                  (id==='animals' ? ' '+LifePath.picnicRule(i).title : '') +
                  (done(id, i) ? ' 완료' : '') +
                  '" href="' +
                  route(id, i) +
                  '">' +
                  (id==='animals' ? '<i aria-hidden="true" class="picnic-face" style="background-position:'+((i-1)%5)*25+'% '+Math.floor((i-1)/5)*100/3+'%"></i>' : '') +
                  (game.faces ? '<img alt="" loading="lazy" src="assets/studio/smile'+game.faces[i-1]+'.webp">' : '') +
                  i +
                  (done(id, i) ? ' ★' : '') +
                  '</a>',
              )
              .join('') +
            '</div>',
        );
        speak(message);
      };
    }
  }
  function refresh() {
    lifeMap();
    const letter = StoryPath.resume();
    el('mail').innerHTML = `<a href="story.html?step=${letter}">${thumb('story')}<span>이야기 우체국 <small>${StoryPath.count()} / 6</small><br>${StoryPath.count()===6?'다시 놀기':read('story.next')?'이어 하기':'새 놀이'} · ${StoryPath.names[letter-1]} ▶</span></a><button aria-label="편지 안내 듣기">♪</button>`;
    el('mail').querySelector('button').onclick = () => speak('이야기 우체국! 강아지를 눌러서 선물을 보내 보자.');
    const stage = EchoPath.resume();
    el('concert').innerHTML = `<a href="echo.html?step=${stage}">${thumb('echo')}<span>달빛 악단 <small>${EchoPath.count()} / 6</small><br>${EchoPath.count()===6?'다시 연주하기':stage+'단계 · '+EchoPath.pieces[stage-1][0]}</span></a><a href="echo.html?step=free">내 곡 만들기</a>`;
    const path = today(),
      next = path.find((id) => read(id) !== day());
    el('count').textContent = ids.filter(selected).length;
    el('dots').innerHTML = path
      .map(
        (id) =>
          `<a href="${url(id)}" aria-label="${games[id][0]}${read(id) === day() ? ' 완료' : ''}" class="${read(id) === day() ? 'done' : ''}">★</a>`,
      )
      .join('');
    el('greeting').textContent = next ? '소은아, 같이 놀자!' : '오늘도 해냈어!';
    el('today').innerHTML = (next ? games[next][0] : '쉬었다 또 만나') + ' <span>▶</span>';
    el('today').href = next ? url(next) : '#stickers';
    el('today').onclick = next
      ? null
      : (e) => {
          e.preventDefault();
          album();
        };
    el('cards').innerHTML = ids
      .map((id, i) => {
        const [name, group] = games[id];
        if (filter !== '모두' && filter !== group) return '';
        const showNew = id === featured && filter === '모두';
        return `<a class="toy${showNew ? ' featured' : ''}"  href="${url(id)}" style="--tone:${colors[i % colors.length]}" data-id="${id}">
        <div>${thumb(id)}</div><strong>${showNew ? '<small>새 놀이</small>' : ''}${name}</strong>${showNew ? '<span>누가 누구에게 선물을 줬을까?</span>' : ''}${selected(id) ? '<i aria-label="스티커 획득">★</i>' : ''}</a>`;
      })
      .join('');
    const { route, first, steps, count, resume } = OrchardPath;
    const done = count(),
      nextStop = resume();
    el('journey').innerHTML = `<div><h2>숲속 숫자 모험</h2>
       <a class="resume" href="${route(nextStop)}">${done === 7 ? '다시 놀기' : done || nextStop ? '이어 하기' : '출발하기'} ▶</a></div>
       <div class="places">${steps
         .map((step, i) => {
           const open = first(step);
           return `<a href="${route(open ?? step.start)}"><img src="assets/${step.art}.webp" alt=""><span>${open === null ? '★' : i + 1} · ${step.name}</span></a>`;
         })
         .join('')}</div>`;
    const on = read('sound') !== 'off';
    el('sound').setAttribute('aria-label', on ? '소리 끄기' : '소리 켜기');
    el('sound').innerHTML =
      `<svg viewBox="0 0 24 24"><path d="M3 9h4l6-5v16l-6-5H3zM${on ? '16 9q3 3 0 6m3-9q5 6 0 12' : '17 10l5 5m0-5l-5 5'}"/></svg>`;
  }
  function open(title, html) {
    el('popup-title').textContent = title;
    el('contents').innerHTML = html;
    el('popup').showModal();
    el('popup').scrollTop = 0;
  }
  function album() {
    const count = ids.filter(selected).length;
    open(
      '내 스티커　' + count + ' / ' + ids.length,
      `<p>${count === ids.length ? '모두 모았어! 가장 재미있던 놀이는 뭐였어?' : '놀이를 하나 마칠 때마다 스티커가 생겨!'}</p>
      <div class="album">${ids.map((id) => `<a href="${url(id)}" class="${selected(id) ? 'won' : ''}">${thumb(id)}${games[id][0]}</a>`).join('')}</div>
      <p>${Garden.persistent ? '이 브라우저에만 저장돼요.' : '저장 공간이 잠겨 있어 기록이 사라질 수 있어요.'}</p>`,
    );
  }
  function family() {
    open(
      '함께 놀아요',
      `<h3>놀이 속도</h3>
      <div class="pace"><button data-level="easy">천천히</button><button data-level="challenge">도전</button></div>
      <p>천천히에서는 토끼를 시간 제한 없이 잡고, 숫자를 1부터 5까지 세면서 시작해요. 도전에서는 토끼 잡기에 시간 제한이 생기고 더 많은 짝을 찾아요. 글씨 인식과 점선 따라 그리기 점수도 확인할 수 있어요.</p>
      <h3>놀이 소리와 반응</h3><div class="pace"><button data-option="music"></button>${navigator.vibrate && !Garden.reduce.matches ? '<button data-option="touch"></button>' : ''}</div>
      <p>음악은 놀이마다 달라요. 전체 소리를 끄면 음악도 쉬어요.</p>
      <h3>숲속 숫자 모험 · ${OrchardPath.count()} / 7</h3><p>직접 센 뒤 두 상자에 똑같이 나눠요. 익숙해지면 한쪽을 더 많이 담아요. 하나를 옮기면 양쪽의 개수는 각각 어떻게 달라질까요?</p><h3>생활 모험에서 마친 단계</h3>
      ${LifePath.ids.map((id) => '<p class="talk"><b>' + LifePath.games[id].title + ' · ' + LifePath.total(id) + ' / ' + LifePath.games[id].max + '</b> ' + LifePath.games[id].skills + '</p>').join('')}
      <h3>이야기 우체국 · ${StoryPath.count()} / 6</h3><p>주는 친구와 받는 친구를 찾고, 두 친구의 역할을 바꿔 답장해요.</p>
      <h3>달빛 악단 · ${EchoPath.count()} / 6</h3><p>두 소리와 쉼을 기억하고, 북을 바꿔 연주해요.</p>
      <h3>오늘 나눌 이야기</h3>${today()
        .map((id) => `<p class="talk"><b>${games[id][0]} · ${games[id][2]}</b>${games[id][7]}</p>`)
        .join('')}
      <p>놀이 순서는 아이가 정해요. 힘들어하면 언제든 쉬어도 좋아요. 스티커와 설정은 이 브라우저에만 저장해요. 소리를 꺼도 듣기 버튼, 낱글자와 단어 그림을 직접 누르면 기기가 한 번 읽어 줘요. 손글씨 판독은 처음에 외부 모델 파일을 내려받아 기기에서 처리해요.</p>`,
    );
    document.querySelectorAll('[data-option]').forEach((b) => {
      const key = b.dataset.option;
      const paint = () => {
        const on = key === 'music' ? read(key) !== 'off' : read(key) === 'on';
        b.textContent = (key === 'music' ? '음악 ' : '진동 ') + (on ? '켜짐' : '꺼짐');
        b.setAttribute('aria-pressed', on);
        b.onclick = () => {
          save(key, on ? 'off' : 'on');
          if (key === 'touch' && !on) navigator.vibrate?.(16);
          paint();
        };
      };
      paint();
    });
    const mark = () =>
      document
        .querySelectorAll('[data-level]')
        .forEach((b) => b.setAttribute('aria-pressed', b.dataset.level === (read('level') || 'easy')));
    mark();
    document.querySelectorAll('[data-level]').forEach(
      (b) =>
        (b.onclick = () => {
          save('level', b.dataset.level);
          mark();
        }),
    );
  }
  for (const name of ['모두', ...new Set(ids.map((id) => games[id][1]))]) {
    const btn = document.createElement('button');
    btn.textContent = name;
    btn.setAttribute('aria-pressed', name === filter);
    btn.onclick = () => {
      filter = name;
      for (const b of el('filters').children) b.setAttribute('aria-pressed', b === btn);
      refresh();
    };
    el('filters').append(btn);
  }
  el('friends').innerHTML = art('friends');
  el('friends').onclick = () => {
    speak('안녕 소은아! 오늘은 어떤 놀이를 해 볼까?');
    if (!Garden.reduce.matches)
      el('friends').animate([{ translate: '0 0' }, { translate: '0 -8%' }, { translate: '0 0' }], {
        duration: 420,
      });
  };
  el('sound').onclick = () => {
    Garden.sound(read('sound') === 'off');
    refresh();
    speak('같이 놀자!');
  };
  el('book').onclick = album;
  el('parent').onclick = family;
  el('close').onclick = () => el('popup').close();
  window.addEventListener('pageshow', refresh);
  refresh();
})();
