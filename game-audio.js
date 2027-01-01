(() => {
  'use strict';
  let ctx = null,
    master = null,
    muted = Garden.read('sound') === 'off',
    started = false,
    timer = null,
    nextNote = 0,
    noteIndex = 0;
  const melody = [
    523.25, 659.25, 783.99, 659.25, 587.33, 698.46, 880, 698.46, 659.25, 783.99, 1046.5, 783.99, 698.46,
    659.25, 587.33, 523.25,
  ];
  const bass = [261.63, 196, 220, 174.61];
  function init() {
    if (ctx) return;
    const AC = window.AudioContext || window.webkitAudioContext;
    if (!AC) return;
    ctx = new AC();
    master = ctx.createGain();
    master.gain.value = muted ? 0 : 0.58;
    master.connect(ctx.destination);
  }
  function tone(freq, when, duration, volume = 0.12, wave = 'triangle', endFreq = null) {
    if (!ctx || muted) return;
    const osc = ctx.createOscillator(),
      gain = ctx.createGain();
    osc.type = wave;
    osc.frequency.setValueAtTime(freq, when);
    if (endFreq) osc.frequency.exponentialRampToValueAtTime(endFreq, when + duration);
    gain.gain.setValueAtTime(0.0001, when);
    gain.gain.exponentialRampToValueAtTime(volume, when + 0.018);
    gain.gain.exponentialRampToValueAtTime(0.0001, when + duration);
    osc.connect(gain);
    gain.connect(master);
    osc.start(when);
    osc.stop(when + duration + 0.025);
  }
  function schedule() {
    if (!ctx || muted || document.hidden) return;
    const now = ctx.currentTime;
    while (nextNote < now + 0.55) {
      const i = noteIndex++ % melody.length;
      tone(melody[i], nextNote, 0.22, 0.045, 'triangle');
      if (i % 4 === 0) tone(bass[Math.floor(i / 4) % bass.length], nextNote, 0.34, 0.035, 'sine');
      nextNote += 0.28;
    }
  }
  function fallbackStart() {
    if (!ctx || muted || timer) return;
    nextNote = ctx.currentTime + 0.08;
    timer = setInterval(schedule, 100);
  }
  function playTrack() {
    if (!document.hidden) fallbackStart();
  }
  function start() {
    init();
    if (!ctx) return;
    ctx.resume();
    if (!started) {
      started = true;
    }
    playTrack();
    updateButton();
  }
  function updateButton() {
    const b = document.getElementById('soeunSoundToggle');
    if (b) {
      b.textContent = muted ? '🔇' : '🔊';
      b.setAttribute('aria-label', muted ? '소리 켜기' : '소리 끄기');
      b.title = muted ? '소리 켜기' : '소리 끄기';
      b.classList.toggle('muted', muted);
    }
  }
  function sfx(name) {
    if (!started) start();
    if (!ctx || muted) return;
    const t = ctx.currentTime + 0.01;
    const seq = {
      pick: [
        [880, 0, 0.09, 0.09],
        [1175, 0.07, 0.12, 0.07],
      ],
      plant: [
        [523, 0, 0.12, 0.12],
        [659, 0.1, 0.13, 0.12],
        [784, 0.2, 0.18, 0.1],
      ],
      water: [
        [988, 0, 0.08, 0.07],
        [1318, 0.08, 0.11, 0.08],
        [1568, 0.16, 0.16, 0.06],
      ],
      fertilizer: [
        [392, 0, 0.12, 0.1],
        [494, 0.1, 0.12, 0.1],
        [659, 0.2, 0.18, 0.09],
      ],
      sun: [
        [659, 0, 0.12, 0.08],
        [784, 0.1, 0.12, 0.09],
        [988, 0.2, 0.25, 0.1],
      ],
      grow: [
        [523, 0, 0.13, 0.1],
        [659, 0.11, 0.13, 0.1],
        [784, 0.22, 0.13, 0.1],
        [1047, 0.33, 0.28, 0.11],
      ],
      eat: [
        [740, 0, 0.08, 0.1],
        [988, 0.07, 0.14, 0.1],
      ],
      wrong: [
        [220, 0, 0.18, 0.1],
        [196, 0.12, 0.2, 0.08],
      ],
      drive: [[196, 0, 0.24, 0.07]],
      crash: [
        [180, 0, 0.22, 0.13],
        [120, 0.08, 0.28, 0.12],
      ],
      win: [
        [523, 0, 0.14, 0.11],
        [659, 0.13, 0.14, 0.11],
        [784, 0.26, 0.14, 0.11],
        [1047, 0.39, 0.3, 0.12],
        [784, 0.72, 0.14, 0.09],
        [1047, 0.86, 0.38, 0.12],
      ],
      toggle: [
        [784, 0, 0.1, 0.08],
        [988, 0.1, 0.13, 0.08],
      ],
    };
    (seq[name] || []).forEach(([f, off, d, v]) =>
      tone(f, t + off, d, v, name === 'drive' ? 'sawtooth' : 'triangle', name === 'drive' ? 330 : null),
    );
  }
  const header = document.querySelector('.topbar,.top');
  if (header && !document.getElementById('soeunSoundToggle')) {
    const b = document.createElement('button');
    b.id = 'soeunSoundToggle';
    b.className = 'sound-toggle';
    b.type = 'button';
    b.textContent = '🔊';
    b.setAttribute('aria-label', '소리 끄기');
    b.title = '소리 끄기';
    header.appendChild(b);
    b.addEventListener('click', () => {
      muted = !muted;
      Garden.sound(!muted);
      if (!started) start();
      if (ctx) master.gain.setTargetAtTime(muted ? 0 : 0.58, ctx.currentTime, 0.04);
      if (muted) {
        if (timer) {
          clearInterval(timer);
          timer = null;
        }
      } else {
        playTrack();
        sfx('toggle');
      }
      updateButton();
    });
  }
  updateButton();
  document.addEventListener(
    'click',
    (e) => {
      if (!started && e.target.closest('.garden-start')) start();
    },
    { capture: true },
  );
  document.addEventListener('visibilitychange', () => {
    if (document.hidden) {
      if (timer) {
        clearInterval(timer);
        timer = null;
      }
    } else if (started && !muted) {
      if (ctx && ctx.state === 'suspended') ctx.resume();
      playTrack();
    }
  });
  window.addEventListener('pagehide', () => {
    clearInterval(timer);
    timer = null;
  });
  window.soeunAudio = { play: sfx };
})();
