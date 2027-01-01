(() => {
  const $ = id => document.getElementById(id);
  const {pieces,done,resume,valid} = EchoPath;
  const labels = {a:'쿵',b:'톡',z:'쉼'};
  const keys = [...$('pads').children];
  const query = new URLSearchParams(location.search).get('step');
  let stage = query==='free'?query:valid(+query)?+query:resume();
  let score, target, line, mode, misses, helped, streak=0, run=0, release;
  const free = () => stage === 'free';
  const swap = () => !free() && stage >= 5;
  const say = message => {
    $('prompt').textContent = message;
    Garden.speak(message);
  };
  function nav() {
    $('pieces').replaceChildren();
    for (const n of [...pieces.map((_,i)=>i+1),'free']) {
      const btn = document.createElement('button');
      btn.textContent = n==='free' ? '작곡' : n + (done(n)?'★':'');
      btn.setAttribute('aria-current',String(n===stage));
      btn.onclick = () => { if(n!==stage || mode==='won') start(n); };
      $('pieces').append(btn);
    }
  }
  function paint(notes=line, active=-1) {
    $('notes').replaceChildren();
    for(let i=0;i<target.length;i++) {
      const cell = document.createElement('span');
      if(notes[i]) cell.dataset.key = notes[i];
      cell.textContent = labels[notes[i]] || '·';
      if (i===active) cell.className='lit';
      $('notes').append(cell);
    }
    if (free()) Garden.save('echo.song',line);
    const editing = mode==='edit', full=line.length===target.length;
    keys.forEach(k=>k.disabled=!editing || full);
    $('undo').disabled=!editing || !line;
    $('listen').disabled=mode==='playing' || (free() && !line);
    $('listen').textContent=mode==='won'?'다시 연주':free()?'모두 지우기':'다시 듣기';
    $('send').disabled=mode!=='won' && (!editing || (free()?!line:!full));
    $('send').textContent=mode==='won' ? (stage===pieces.length?'작곡하기':'다음 곡 ▶') : '연주하기';
  }
  function clear() {
    clearTimeout(release);
    delete $('player').dataset.hit;
    keys.forEach(k=>k.classList.remove('lit'));
  }
  function hit(key) {
    clear();
    const pad=keys.find(k=>k.dataset.key===key);
    pad.classList.add('lit');
    if(!Garden.reduce.matches) {
      void $('player').offsetWidth;
      $('player').dataset.hit=key;
    }
    if(key!=='z') soeunAudio.play(key==='a'?'lowDrum':'highDrum');
    release=setTimeout(clear,380);
  }
  async function play(notes, title, finish) {
    const ticket=++run;
    mode='playing';
    World.soloDrums(true);
    window.speechSynthesis?.cancel();
    $('prompt').textContent=title;
    paint('');
    for(let i=0;i<notes.length;i++){
      if(ticket!==run)return;
      paint(notes.slice(0,i+1),i);
      hit(notes[i]);
      await new Promise(r=>setTimeout(r,Garden.easy?670:510));
    }
    if(ticket!==run)return;
    mode='edit';
    World.soloDrums(false);
    finish();
    paint();
  }
  function listen() {
    play(score,'펭귄의 연주를 잘 봐!',()=>{
      say(swap()?'쿵과 톡을 바꿔 봐. 쉼은 그대로!':'이제 네 차례야!');
    });
  }
  function start(n) {
    ++run;
    World.soloDrums(false);
    clear();
    stage=n;
    history.replaceState(null,'','?step='+stage);
    misses=0;
    helped=false;
    line='';
    mode='edit';
    nav();
    if(free()) {
      const saved=Garden.read('echo.song') || '';
      line=/^[abz]{1,8}$/.test(saved)?saved:'';
      target='........';
      $('rule').textContent='내 곡 만들기';
      paint();
      say(line.length===target.length?'연주하거나 한 칸 지워 봐!':'원하는 대로 채워 봐!');
    } else {
      if(!done(n)) Garden.save('echo.next',String(n));
      const [title,notes]=pieces[n-1];
      score=notes;
      target=swap()?score.replace(/[ab]/g,k=>k==='a'?'b':'a'):score;
      $('rule').textContent=swap()?'쿵 ↔ 톡  ·  쉼은 그대로':n+'곡 · '+title;
      listen();
    }
  }
  keys.forEach(k=>k.onclick=()=>{
    if(mode!=='edit'||line.length===target.length)return;
    line+=k.dataset.key;
    hit(k.dataset.key);
    World.pulse();
    paint();
    $('prompt').textContent=line.length===target.length?'연주하기를 눌러 봐!':free()?'내 곡을 들을 수 있어!':'다음 소리는?';
  });
  $('undo').onclick=()=>{line=line.slice(0,-1);paint();$('prompt').textContent='다시 골라 봐!'};
  $('listen').onclick=()=>{
    if(mode==='won')return start(stage);
    if(free()){line='';paint();say('새 곡을 만들어 봐!');return}
    helped=true;
    listen();
  };
  $('send').onclick=()=>{
    if(mode==='won')return start(stage===pieces.length?'free':stage+1);
    play(line,'네가 만든 소리야!',()=>{
      if(free())return say('한 칸씩 바꿔 봐도 좋아!');
      if(line!==target){
        streak=0;
        helped=true;
        const i=[...line].findIndex((k,j)=>k!==target[j]);
        line=line.slice(0,i);
        if(++misses>=2){
          hit(target[i]);
          say((i+1)+'번째는 '+labels[target[i]]+'! 이어서 해 봐.');
        }else say((i+1)+'번째부터 다시 해 보자!');
        return;
      }
      mode='won';
      streak=helped?0:streak+1;
      Garden.save('echo.done.'+stage,'yes');
      Garden.award();
      nav();
      soeunAudio.play('delivered');
      say(stage===pieces.length?'이제 내 곡을 만들자!':streak>=2?'혼자 연속 성공! 다음 곡도 해 볼까?':'멋진 연주야!');
    });
  };
  function help() {
    if(free()) return ['두 북과 쉼으로 곡을 만들어 봐.', '연주하기로 들어 봐!'];
    if(swap()) return ['쿵은 톡으로, 톡은 쿵으로!', '쉼은 그대로 두고 연주해 봐.'];
    return ['펭귄의 연주를 따라 해 봐.', '달이 뜨면 쉼을 눌러 줘!'];
  }
  if (!Garden.reduce.matches) {
    for (const key of Object.keys(labels)) {
      const img = new Image();
      img.src = 'assets/echo/'+key+'.webp';
    }
  }
  Garden.begin('echo',()=>start(stage),undefined,help);
})();
