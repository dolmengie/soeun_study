// Shared helpers for the miniatures and the three story games in play.html.
const Studio = (() => {
  const el = (id) => document.getElementById(id);
  const image = (name, alt = '') => '<img src="assets/studio/' + name + '.webp" alt="' + alt + '">';
  const actor = (i, animation) =>
    Garden.reduce.matches
      ? '<i class="pal" style="background-position:' + (i % 5) * 25 + '% 100%"></i>'
      : image(animation);
  function explain(id, text) {
    el(id).textContent = text;
    Garden.speak(text);
  }
  // A short filtered noise burst follows the touched object on the existing audio bus.
  function sound(kind) {
    if (!rabbitSoundOn || document.hidden) return;
    const ctx = rabbitAudio();
    if (!ctx) return;
    const [duration, hz, end, volume] = {
      rinse: [0.46, 1850, 440, 0.058],
      brush: [0.26, 3400, 940, 0.066],
      brushUp: [0.26, 940, 3400, 0.075],
      pour: [0.21, 920, 155, 0.095],
    }[kind];
    const source = ctx.createBufferSource(),
      filter = ctx.createBiquadFilter(),
      output = ctx.createGain();
    source.buffer = ctx.createBuffer(1, Math.floor(ctx.sampleRate * duration), ctx.sampleRate);
    const data = source.buffer.getChannelData(0);
    for (let k = 0; k < data.length; k++) data[k] = Math.random() * 2 - 1;
    const t = ctx.currentTime;
    filter.type = 'bandpass';
    filter.frequency.setValueAtTime(hz, t);
    filter.frequency.exponentialRampToValueAtTime(end, t + duration);
    output.gain.setValueAtTime(0.001, t);
    output.gain.linearRampToValueAtTime(volume, t + 0.025);
    output.gain.exponentialRampToValueAtTime(0.001, t + duration);
    source.connect(filter).connect(output);
    World.connectEffect(ctx, output, rabbitMasterGain);
    source.start();
  }
  function recipe() {
    const next = cookingRecipe.ingredients[cookingAdded.length];
    if (!next) return;
    const step = cookingAdded.length + 1;
    if (cookingStage >= 4) {
      const pair = cookingRecipe.ingredients.slice(step - 1, step + 1);
      el('cookingInstruction').innerHTML = pair.map(x => World.pic(x[0]) + x[1]).join(' › ');
      Garden.speak('이번엔 ' + pair.map(x => x[1]).join(', 그다음은 ') + '!');
      return;
    }
    el('cookingInstruction').innerHTML = step + '번째 ' + World.pic(next[0]) + ' ' + next[1];
    Garden.speak(step + '번째 재료는 ' + next[1] + '!');
  }
  function changes() {
    const remain = cookingRecipe.ingredients.filter((x) => !cookingAdded.some((y) => y[0] === x[0]));
    el('cookingSub').hidden = !remain.length || cookingStage === 1;
    if (!remain.length) return;
    const remember = cookingStage >= (Garden.easy ? 3 : 2);
    el('cookingInstruction').innerHTML = remember
      ? cookingAdded.length + 1 + '번째 재료를 기억해 봐!'
      : (cookingStage === 1 ? '필요한 재료　' : '순서대로　') +
        remain.map((x) => World.pic(x[0])).join(cookingStage === 1 ? ' ' : ' › ');
    el('cookingSub').textContent = cookingStage >= 4 ? '묶어 보기' : '힌트 듣기';
  }
  const showPlate = () => image('plate' + ((cookingStage - 1) % 6), cookingRecipe.name);
  function wash() {
    const board = el('poopBoard');
    el('poopNext').hidden = true;
    el('poopCount').textContent = '물 내리기 완료';
    el('poopToilets').textContent = '손 씻기';
    el('replayVisit').hidden = true;
    const steps = ['비누칠', '헹구기', '닦기'],
      pictures = ['🧼', '💧', '🧻'];
    board.innerHTML =
      '<div class="washing"><div class="helper">' +
      actor(19, 'hop') +
      '</div><div class="washSteps">' +
      poopShuffle([0, 1, 2])
        .map(
          (i) =>
            '<button data-wash="' +
            i +
            '">' +
            World.pic(pictures[i]) +
            '<span>' +
            steps[i] +
            '</span></button>',
        )
        .join('') +
      '</div></div>';
    let step = 0;
    const hints = ['젖은 손에 비누 거품을 내자!', '손가락 사이까지 물로 헹구자!', '이제 손을 뽀송하게 닦자!'];
    explain('poopMessage', hints[0]);
    board.querySelectorAll('[data-wash]').forEach(
      (btn) =>
        (btn.onclick = () => {
          if (step !== Number(btn.dataset.wash)) {
            explain('poopMessage', hints[step]);
            World.pop(board.querySelector('[data-wash="' + step + '"]'));
            return;
          }
          btn.disabled = true;
          World.pop(btn);
          sound(step === 1 ? 'rinse' : 'brush');
          rabbitSfx('pop');
          step++;
          if (step === 3) {
            LifePath.complete('poop',poopStage);
            Garden.award();
            rabbitSfx('win');
            explain('poopMessage', '보송보송! 다음에도 순서를 기억해 줘!');
            const next = el('poopNext');
            next.textContent = poopStage===LifePath.games.poop.max?'처음부터 ▶':'다음 단계 ▶';
            next.hidden = false;
            next.onclick = () => {
              poopStage=poopStage%LifePath.games.poop.max+1;
              poopBegin();
            };
          } else explain('poopMessage', hints[step]);
        }),
    );
  }
  return { sound, image, actor, recipe, changes, showPlate, wash, explain };
})();
