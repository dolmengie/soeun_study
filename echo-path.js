const EchoPath = (() => {
  const pieces = [
    ['첫 인사', 'ab'], ['한 번 쉬고', 'azb'], ['두드리고 쉬고', 'bbza'],
    ['작은 메아리', 'azba'], ['북 바꾸기', 'abz'], ['달빛 듀엣', 'bzab'],
  ];
  const done = n => Garden.read('echo.done.' + n) === 'yes';
  const count = () => pieces.filter((_,i) => done(i+1)).length;
  const valid = n => Number.isInteger(n) && n >= 1 && n <= pieces.length;
  function resume() {
    const n = Number(Garden.read('echo.next'));
    return valid(n) && !done(n) ? n : pieces.findIndex((_,i) => !done(i+1)) + 1 || 1;
  }
  return { pieces, done, count, resume, valid };
})();
