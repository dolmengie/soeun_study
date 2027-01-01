// The counting game and both market chapters share one sticker, with separate progress.
const OrchardPath = (() => {
  const steps = [
    { name: '세어 보기', start: 0, end: 0, art: 'garden/number' },
    { name: '똑같이 나눠요', start: 1, end: 3, art: 'orchard/bunny' },
    { name: '주문에 맞춰요', start: 4, end: 6, art: 'orchard/bear' },
  ];
  const done = (n) => (n === 0 ? !!Garden.read('numberCounted') : Garden.read('market.' + n) === 'yes');
  const first = (step) => {
    for (let i = step.start; i <= step.end; i++) if (!done(i)) return i;
    return null;
  };
  const route = (n) => (n === 0 ? Garden.url('number') : 'orchard.html?round=' + n);
  function resume() {
    const n = Number(Garden.read('market.resume'));
    if (Number.isInteger(n) && n > 0 && n <= 6 && !done(n)) return n;
    return steps.map(first).find((i) => i !== null) ?? 0;
  }
  const count = () => Array.from({ length: 7 }, (_, i) => done(i)).filter(Boolean).length;
  function complete(n) {
    if (done(n)) return;
    Garden.save(n ? 'market.' + n : 'numberCounted', 'yes');
    if (n) Garden.save('market.resume', String(n < 6 ? n + 1 : 0));
  }
  return { steps, done, first, route, resume, count, complete };
})();
