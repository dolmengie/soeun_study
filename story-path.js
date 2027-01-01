const StoryPath = (() => {
  const names = ['무엇을?', '누구에게?', '두 칸 채우기', '누가 줬지?', '받은 친구', '답장 보내기'];
  const valid = (n) => Number.isInteger(n) && n >= 1 && n <= names.length;
  const done = (n) => Garden.read('story.done.' + n) === 'yes';
  const count = () => names.filter((_, i) => done(i + 1)).length;
  function resume() {
    const n = Number(Garden.read('story.next'));
    return valid(n) ? n : 1;
  }
  function finish(n) {
    Garden.save('story.done.' + n, 'yes');
    const next = Array.from({ length: names.length }, (_, i) => ((n + i) % names.length) + 1).find(
      (i) => !done(i),
    );
    Garden.save('story.next', String(next || 1));
    return next;
  }
  return { names, valid, done, count, resume, finish };
})();
