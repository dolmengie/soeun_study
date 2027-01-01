// Shared by every play scene. Keep the selected track in a single media element.
const World = (() => {
  const food = [
    '🍎',
    '🍓',
    '🍇',
    '🍌',
    '🥕',
    '🥬',
    '🍊',
    '🐟',
    '🌰',
    '💧',
    '☀️',
    '🪴',
    '🌱',
    '🌸',
    '⭐',
    '🍋',
    '🫐',
    '🍅',
    '🦷',
    '🧼',
  ];
  const animals = [
    '🐰',
    '🐵',
    '🐘',
    '🐼',
    '🦒',
    '🐧',
    '🐶',
    '🐱',
    '🐻',
    '🐮',
    '🐔',
    '🐢',
    '🐿️',
    '🦁',
    '🦓',
    '🦛',
    '🦜',
    '🐫',
    '🐑',
    '🐲',
  ];
  function tile(file, i) {
    return (
      '<i aria-hidden="true" class="model ' +
      file +
      '" style="background-position:' +
      (i % 5) * 25 +
      '% ' +
      (Math.floor(i / 5) * 100) / 3 +
      '%"></i>'
    );
  }
  const face = (i) => tile('faces', i);
  // Cells correspond to the Blender pantry sheet. Use these only in the studios.
  const pantry = [
    '🥝',
    '🍍',
    '🍞',
    '🧀',
    '🫑',
    '🍄',
    '🫒',
    '🌽',
    '🧅',
    '🥔',
    '🥦',
    '🧄',
    '🥒',
    '🥚',
    '🥓',
    '🫛',
    '🌭',
    '🥩',
    '🍤',
    '🍚',
    '🎋',
    '🌵',
    '🦴',
    '🍯',
    '🌾',
    '🪷',
    '🍪',
    '🌻',
    '🍉',
    '🥖',
    '김',
    '🍗',
    '🥯',
    '🧻',
    '🍃',
  ];
  function pic(s) {
    if (['poop', 'cooking', 'animals'].includes(document.body.dataset.game)) {
      const i = pantry.indexOf(s);
      if (i >= 0)
        return (
          '<i class="model pantry" style="background-position:' +
          ((i % 7) * 100) / 6 +
          '% ' +
          Math.floor(i / 7) * 25 +
          '%" aria-hidden="true"></i>'
        );
    }
    s =
      {
        '🐇': '🐰',
        '🐈': '🐱',
        '🌞': '☀️',
        '☀': '☀️',
        '🌟': '⭐',
        '🌿': '🥬',
        '🍃': '🥬',
        '🌷': '🌸',
        '🐠': '🐟',
        '🍏': '🍎',
      }[s] || s;
    if (animals.includes(s)) return face(animals.indexOf(s));
    return food.includes(s) ? tile('food-model', food.indexOf(s)) : s;
  }
  let track,
    button,
    bus,
    gain,
    solo = false,
    ducked = false,
    timer,
    active = true,
    blocked = false;
  function volume() {
    const studio = ['animals', 'brush', 'poop', 'cooking'].includes(document.body.dataset.game);
    const target = solo ? 0.028 : studio
      ? ducked
        ? 0.045
        : 0.33
      : ducked
        ? 0.067
        : document.body.classList.contains('market')
          ? 0.245
          : 0.39;
    if (gain) gain.gain.setTargetAtTime(target, bus.currentTime, ducked ? 0.035 : 0.18);
    else if (track) track.volume = target;
  }
  function duck(message) {
    clearTimeout(timer);
    ducked = !!message;
    volume();
    if (!message) return;
    const release = () => {
      if (timer === timeout) duck();
    };
    const timeout = (timer = setTimeout(release, Math.max(5000, message.text.length * 370)));
    message.onend = message.onerror = release;
  }
  function sync() {
    if (!track) return;
    const master = Garden.read('sound') !== 'off',
      on = master && Garden.read('music') !== 'off';
    button.setAttribute('aria-pressed', String(on && !blocked));
    button.title = master
      ? blocked
        ? '음악 다시 재생'
        : on
          ? '음악 끄기'
          : '음악 켜기'
      : '소리와 음악 켜기';
    button.setAttribute('aria-label', button.title);
    if (!active || !on || document.hidden) {
      track.pause();
      duck();
      return;
    }
    if (!bus) {
      const AC = window.AudioContext || window.webkitAudioContext;
      if (AC)
        try {
          bus = new AC();
          const output = bus.createGain();
          bus.createMediaElementSource(track).connect(output);
          output.connect(bus.destination);
          gain = output;
        } catch {}
    }
    bus?.resume().catch(() => {});
    volume();
    if (track.paused)
      track.play().catch((err) => {
        if (err.name !== 'AbortError') {
          blocked = true;
          button.setAttribute('aria-pressed', 'false');
          button.title = '음악 다시 재생';
          button.setAttribute('aria-label', button.title);
        }
      });
  }
  function mount(id) {
    const home = document.querySelector('#soeunHomeButton,.home');
    const header = home.parentElement;
    header.classList.add('world-nav');
    const mute =
      document.getElementById(id === 'rabbit' ? 'rabbitSoundToggle' : 'practiceSoundToggle') ||
      document.getElementById('soeunSoundToggle');
    button = document.createElement('button');
    button.id = 'musicToggle';
    button.textContent = '♫';
    track = document.createElement('audio');
    track.id = 'musicTrack';
    track.loop = true;
    track.preload = 'none';
    track.src = 'assets/music/' + id + '.mp3';
    document.body.append(track);
    header.append(button, mute);
    button.onclick = () => {
      const muted = Garden.read('sound') === 'off';
      Garden.save('music', muted || blocked || Garden.read('music') === 'off' ? 'on' : 'off');
      blocked = false;
      if (muted) mute.click();
      else sync();
    };
    sync();
  }
  function pop(el) {
    if (!el || Garden.reduce.matches) return;
    el.animate([{ scale: '.88' }, { scale: '1.08', offset: 0.56 }, { scale: '1' }], {
      duration: 380,
      easing: 'ease-out',
    });
  }
  function flight(from, to, html) {
    if (!from || !to || Garden.reduce.matches || !to.getClientRects().length) return;
    const a = from.getBoundingClientRect ? from.getBoundingClientRect() : from,
      b = to.getBoundingClientRect(),
      dx = b.left + b.width / 2 - a.left - a.width / 2,
      dy = b.top + b.height / 2 - a.top - a.height / 2;
    const item = document.createElement('div');
    item.className = 'flight';
    item.style.left = a.left + a.width / 2 + 'px';
    item.style.top = a.top + a.height / 2 + 'px';
    item.innerHTML = html;
    document.body.append(item);
    const anim = item.animate(
      [
        { transform: 'translate(0,0)' },
        {
          transform: 'translate(' + dx * 0.52 + 'px,' + (dy * 0.48 - 54) + 'px) rotate(24deg) scale(1.22)',
        },
        { transform: 'translate(' + dx + 'px,' + dy + 'px) scale(.56)', opacity: 0.55 },
      ],
      { duration: 460, easing: 'ease-in-out' },
    );
    anim.onfinish = () => {
      item.remove();
      pop(to);
    };
    anim.oncancel = () => item.remove();
  }
  // The effect follows the touched object, while the score stays centered.
  let touchX = 0,
    lastTouch = -Infinity;
  document.addEventListener(
    'pointerdown',
    (e) => {
      touchX = e.clientX;
      lastTouch = performance.now();
    },
    { capture: true, passive: true },
  );
  function connectEffect(context, node, output) {
    if (!context.createStereoPanner || performance.now() - lastTouch > 600) {
      node.connect(output);
      return;
    }
    const panner = context.createStereoPanner();
    panner.pan.value = Math.max(-0.55, Math.min(0.55, (touchX / innerWidth - 0.5) * 1.15));
    node.connect(panner);
    panner.connect(output);
  }
  function pulse() {
    if (Garden.read('touch') === 'on' && !Garden.reduce.matches && !document.hidden)
      navigator.vibrate?.(16);
  }
  document.addEventListener('visibilitychange', sync);
  window.addEventListener('pagehide', () => {
    active = false;
    sync();
  });
  window.addEventListener('pageshow', () => {
    active = true;
    sync();
  });
  function soloDrums(active) {
    solo = active;
    if (track) volume();
  }
  return { soloDrums, mount, pic, face, pop, connectEffect, pulse, flight, sync, duck };
})();
