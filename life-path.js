// Four optional story paths. Original game URLs still start at the first lesson.
const LifePath = (() => {
  function picnicRule(n) {
    if (n >= 17)
      return { mode: 'down', title: '별 많은 순서', symbol: '3 → 2 → 1', cue: '별이 많은 친구부터 나눠 줘!' };
    if (n >= 14)
      return { mode: 'up', title: '별 적은 순서', symbol: '1 → 2 → 3', cue: '별이 적은 친구부터 나눠 줘!' };
    if (n >= 10)
      return { mode: 'reverse', title: '거꾸로', symbol: '←', cue: '오른쪽 끝부터 거꾸로 나눠 줘!' };
    return {
      mode: 'forward',
      title: n < 4 ? '짝 찾기' : '차례 기억',
      symbol: '→',
      cue: '왼쪽부터 차례로 나눠 줘!',
    };
  }
  const games = {
    animals: {
      title: '숲속 소풍',
      max: 18,
      art: 'garden/animals',
      task: '친구와 먹이를 짝지어 차례대로 나눠 줘.',
      skills: '짝짓기 · 순서 기억 · 거꾸로 재현 · 별 개수 비교',
      friends:
        '토끼 원숭이 코끼리 판다 기린 펭귄 강아지 고양이 곰 소 닭 거북이 다람쥐 사자 얼룩말 하마 앵무새 낙타'.split(
          ' ',
        ),
    },
    cooking: {
      title: '곰돌이 식당',
      max: 6,
      art: 'studio/plate1',
      task: '주문 그림을 보고 재료를 담아 줘.',
      skills: '관찰 · 순서 기억',
    },
    brush: {
      title: '반짝 치과',
      friends: ['토끼', '고양이', '양', '드래곤', '곰', '판다', '하마', '사자'],
      faces: [0, 7, 18, 19, 8, 3, 15, 13],
      max: 8,
      art: 'studio/tooth2',
      task: '치약을 묻혀 닦고 물컵으로 헹궈 줘.',
      skills: '도구 선택 · 방향과 순서 기억',
    },
    poop: {
      title: '토끼 화장실',
      max: 5,
      art: 'studio/room0',
      task: '토끼가 앉은 차례대로 물을 내리고 손을 씻자.',
      skills: '위치 기억 · 손 씻기',
    },
  };
  const ids = Object.keys(games);
  const valid = (id, n) => Number.isInteger(n) && n > 0 && n <= games[id].max;
  const key = (id, n) => 'life.' + id + '.' + n;
  const done = (id, n) => Garden.read(key(id, n)) === 'yes';
  const stages = (id) => Array.from({ length: games[id].max }, (_, i) => i + 1);
  const total = (id) => stages(id).filter((n) => done(id, n)).length;
  function resume(id) {
    const n = Number(Garden.read(key(id, 'next')));
    return valid(id, n) && !done(id, n) ? n : stages(id).find((k) => !done(id, k)) || 1;
  }
  function initial(id) {
    const value = Number(new URLSearchParams(location.search).get('step'));
    return valid(id, value) ? value : 1;
  }
  function route(id, n = resume(id)) {
    const base = Garden.url(id);
    return base + (base.includes('?') ? '&' : '?') + 'step=' + n;
  }
  function enter(id, n) {
    if (!valid(id, n)) return;
    const url = new URL(location.href);
    if ((n !== 1 || url.searchParams.has('step')) && url.searchParams.get('step') !== String(n)) {
      url.searchParams.set('step', n);
      history.replaceState(history.state, '', url);
    }
    Garden.save('life.last', id);
    if (!done(id, n)) Garden.save(key(id, 'next'), String(n));
  }
  function complete(id, n) {
    if (!valid(id, n) || done(id, n)) return;
    Garden.save(key(id, n), 'yes');
    Garden.save(key(id, 'next'), String(n + 1));
  }
  function tips(id) {
    if (!ids.includes(id)) return null;
    const n = initial(id);
    if (id === 'animals' && n > 1) return ['주문을 보고 기억했어를 눌러.', picnicRule(n).cue];
    if (id === 'brush' && n >= 6) {
      if (document.querySelector('#brushGame[data-phase="rinse"]'))
        return ['물컵을 누르고', '거품을 하나씩 헹궈 줘!'];
      return [
        n === 8 ? '치약을 누르고 위아래 줄을 번갈아!' : '치약을 누르고 얼룩에서 시작해.',
        '윗니는 아래로, 아랫니는 위로! 끝나면 물컵!',
      ];
    }
    if (id === 'brush' && n > 1) return ['치약을 누르고 얼룩을 모두 닦아.', '물컵을 누르고 거품을 톡톡!'];
    if (id === 'cooking' && n > 1) return ['주문을 보고 기억했어를 눌러.', '그림 순서대로 담아 줘!'];
    if (id === 'poop' && document.querySelector('.washing'))
      return ['비누로 손을 씻어 줘.', '헹구고 물기를 닦아 줘!'];
    if (id === 'poop' && n === 5) return ['토끼가 앉은 곳을 기억해.', '마지막부터 거꾸로 물을 내려 줘!'];
    return null;
  }
  return { picnicRule, tips, games, ids, total, stages, done, initial, resume, route, enter, complete };
})();
