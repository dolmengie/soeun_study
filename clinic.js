// The launch hook and the legacy stage links in play.html share these entry points.
let brushStage = 1, brushLoaded = false;
const brushRemainingTargets = () => ({
  rotten: document.querySelectorAll('#brushTeeth .rotten').length,
  foamed: document.querySelectorAll('#brushTeeth .foamy').length,
  cleaned: document.querySelectorAll('#brushTeeth .clean').length,
});
const brushStart = (() => {
  const game = $('brushGame'), teeth = $('brushTeeth'), cup = $('brushCup');
  const {friends, faces} = LifePath.games.brush;
  let lastChoice=-Infinity;
  let columns, total, visit, selected, gesture, helped, streak = 0, resetLook, ghost;
  const row = t => Number(t.dataset.tooth) < columns ? 'top' : 'bottom';
  const direction = t => row(t) === 'top' ? 'down' : 'up';
  const say = text => Studio.explain('brushMessage', text);
  const marked = () => [...teeth.querySelectorAll('.rotten')];
  function turn() {
    if (brushStage < 4) return null;
    const first = brushStage === 8 ? visit%2===0 : brushStage%2===0;
    const wanted = first ? 'top' : 'bottom';
    return marked().some(t=>row(t)===wanted) ? wanted : first ? 'bottom' : 'top';
  }
  function cue() {
    if (!brushLoaded) return '치약을 눌러 시작해 봐!';
    if (!marked().length) return brushStage===1 || cup.ariaPressed==='true'
      ? '파란 거품을 하나씩 톡!' : '물컵을 먼저 눌러 줘!';
    if (brushStage<4) return '갈색 얼룩을 톡 누르거나 쓸어 봐!';
    const top = turn()==='top';
    if (brushStage<6) return top?'위쪽 얼룩부터 닦아 줘!':'아래쪽 얼룩부터 닦아 줘!';
    if (brushStage===8 && visit) return top?'이번엔 윗니! 어느 쪽으로 쓸까?':'이번엔 아랫니! 어느 쪽으로 쓸까?';
    return top?'윗니 얼룩을 아래로 쓱 ↓':'아랫니 얼룩을 위로 쓱 ↑';
  }
  function paint() {
    const {rotten,foamed,cleaned} = brushRemainingTargets();
    game.dataset.phase = !brushLoaded?'paste':rotten?'scrub':foamed?'rinse':'done';
    $('brushProgress').textContent='반짝 '+cleaned+' / '+total+' · 얼룩 '+rotten+' · 거품 '+foamed;
    $('brushMessage').textContent=cue();
    for (const t of teeth.children) {
      t.setAttribute('aria-label',(row(t)==='top'?'윗니 ':'아랫니 ')+(Number(t.dataset.tooth)%columns+1)+'번 '+
        (t.matches('.rotten')?'얼룩':t.matches('.foamy')?'거품':'깨끗함'));
    }
  }
  function look(x) {
    if (Garden.reduce.matches) return;
    const r = teeth.getBoundingClientRect();
    const eyes=$('clinicEyes');
    eyes.style.translate=Math.max(-2,Math.min(2,(x-r.left-r.width/2)*4/r.width))+'% 1.3%';
    clearTimeout(resetLook);
    resetLook=setTimeout(()=>eyes.style.translate='',900);
  }
  function clearGhost() {
    ghost?.remove();
    ghost=null;
    game.querySelectorAll('.example').forEach(el=>el.classList.remove('example'));
  }
  function tool(x,y,kind='suds') {
    clearGhost();
    ghost=document.createElement('i');
    ghost.className='clinic-pointer '+kind;
    ghost.setAttribute('aria-hidden','true');
    document.body.append(ghost);
    moveTool(x,y);
  }
  function moveTool(x,y) {
    ghost.style.left=x+'px';
    ghost.style.top=y+'px';
    ghost.classList.toggle('flip',x>innerWidth/2);
    look(x);
  }
  function showStroke(t, demo=false) {
    const r=t.getBoundingClientRect(), sign=direction(t)==='down'?1:-1;
    look(r.left+r.width/2);
    if (Garden.reduce.matches) return;
    tool(r.left+r.width/2,r.top+r.height/2);
    const item=ghost;
    const motion=item.animate([{translate:'0 '+(-sign*14)+'px'},{translate:'0 '+(sign*12)+'px',offset:.72},
      {translate:'0 '+(sign*9)+'px',opacity:0}],{duration:demo?820:370,iterations:demo?2:1});
    motion.onfinish=()=>{if(ghost===item)clearGhost()};
  }
  function select(t) {
    selected?.classList.remove('chosen');
    if (selected && !t) lastChoice=performance.now();
    selected=t;
    if(t)t.classList.add('chosen');
    $('brushDemo').textContent=t?'↑ 위로':'시범 보기';
    $('brushRetry').textContent=t?'↓ 아래로':'다시 하기';
    game.classList.toggle('choosing',!!t);
  }
  function hint() {
    helped=true;
    clearGhost();
    const t=selected || marked().find(t=>!turn()||row(t)===turn());
    if (!brushLoaded || !t) {
      const el=!brushLoaded?$('brushPaste'):cup.ariaPressed==='true'||brushStage===1?teeth.querySelector('.foamy'):cup;
      el?.classList.add('example');
      say(cue());
      return;
    }
    showStroke(t,true);
    t.classList.add('example');
    say(brushStage<6?cue():direction(t)==='down'?'윗니에서 아래로 쓸어 봐! ↓':'아랫니에서 위로 쓸어 봐! ↑');
  }
  function paste() {
    if(brushLoaded||game.dataset.phase==='done')return;
    clearGhost();
    brushLoaded=true;
    rabbitTone(740,.13,'sine',.055);
    paint();
    Garden.speak(cue());
  }
  function foam(t,dir) {
    if (!brushLoaded) return hint();
    if (!t.matches('.rotten'))return;
    clearGhost();
    select(null);
    if (turn() && row(t)!==turn()) return hint();
    if (brushStage>=6) {
      if (!dir) {
        select(t);
        say('어느 쪽으로 닦을까? 화살표를 골라 줘!');
        return;
      }
      if(dir!==direction(t))return hint();
    }
    const previous=turn();
    showStroke(t);
    t.classList.replace('rotten','foamy');
    visit++;
    Studio.sound(direction(t)==='up'?'brushUp':'brush');
    World.pulse();
    paint();
    if (turn()!==previous || !marked().length) Garden.speak(cue());
  }
  function chooseCup() {
    if (!brushLoaded || !teeth.querySelector(".foamy") || (brushStage>1 && marked().length)) return hint();
    clearGhost();
    cup.ariaPressed='true';
    say('거품을 하나씩 톡 눌러 봐!');
  }
  function rinse(t) {
    if(!t.matches('.foamy'))return;
    if(brushStage>1 && (marked().length || cup.ariaPressed!=='true'))return hint();
    clearGhost();
    t.classList.replace('foamy','clean');
    Studio.sound('rinse');
    rabbitTone(660+brushRemainingTargets().cleaned*45,.13,'sine',.042);
    World.pop(t);
    paint();
    if (brushRemainingTargets().cleaned===total)finish();
  }
  // A touch may generate a compatibility click on the newly opened result.
  // Only a fresh press on this sheet or keyboard activation may follow a link.
  let sheetPressed=false;
  $('brushResult').onpointerdown=()=>{sheetPressed=true};
  // A synthesized mousedown can move focus before the click guard runs.
  $('brushResult').addEventListener('mousedown',e=>{
    if (!sheetPressed) e.preventDefault();
  },true);
  $('brushResult').addEventListener('click',e=>{
    if(e.detail && !sheetPressed){e.preventDefault();e.stopPropagation()}
    sheetPressed=false;
  },true);
  function resultOpen(on) {
    for (const child of game.querySelector('.brush-panel').children) {
      if (child!==$('brushResult')) child.inert=on;
    }
    $('brushResult').classList.toggle('show',on);
    requestAnimationFrame(()=>{
      if (on && game.dataset.phase==='done') $('brushContinue').focus({preventScroll:true});
      else if (!on && game.dataset.phase==='paste') $('brushPaste').focus({preventScroll:true});
    });
  }
  function finish() {
    sheetPressed=false;
    streak=helped?0:streak+1;
    LifePath.complete('brush',brushStage);
    Garden.award();
    const all=LifePath.total('brush')===8;
    $('brushResultFace').innerHTML=World.face(faces[brushStage-1]);
    $('brushResultTitle').textContent=all?'모든 동물을 도와줬어!':friends[brushStage-1]+' 이가 반짝반짝!';
    $('brushResultText').textContent=streak>=2?'혼자서 연속 성공! 다음 도전도 해 볼까?':'얼룩을 닦고 거품도 헹궜어!';
    $('brushContinue').textContent=brushStage===8?'처음부터 다시 ▶':friends[brushStage]+' 만나기 ▶';
    resultOpen(true);
    rabbitSfx('win');
  }
  function activate(t,dir) {
    if(!t||game.dataset.phase==='done')return;
    if(t.matches('.rotten'))foam(t,dir);
    else if(t.matches('.foamy'))rinse(t);
  }
  // Lock the origin tooth. Crossing a row or dragging across the board cannot clear a second tooth.
  function begin(e) {
    if(gesture || !e.isPrimary || e.button!==0 || game.dataset.phase==='done')return;
    const t=e.target.closest('.brush-tooth');
    const kind=e.currentTarget===cup?'mug':brushLoaded?'suds':'wand';
    if(!t && e.currentTarget===teeth)return;
    gesture={id:e.pointerId,t,x:e.clientX,y:e.clientY,kind,moved:false};
    e.currentTarget.setPointerCapture(e.pointerId);
    if (t) look(e.clientX);
  }
  function move(e) {
    const g=gesture;
    if(!g||g.id!==e.pointerId)return;
    if(!g.moved && Math.hypot(e.clientX-g.x,e.clientY-g.y)>=6) {
      g.moved=true;
      tool(e.clientX,e.clientY,g.t?.matches('.foamy')?'mug':g.kind);
    }
    if(g.moved && ghost)moveTool(e.clientX,e.clientY);
  }
  function stop(e) {
    const g=gesture;
    if(!g || (e && e.pointerId!==g.id))return;
    gesture=null;
    clearGhost();
    if(!e || e.type!=='pointerup')return;
    const hit=document.elementFromPoint(e.clientX,e.clientY);
    const tooth=hit?.closest('.brush-tooth');
    if (g.t) {
      const x=e.clientX-g.x,y=e.clientY-g.y;
      if(!g.moved && tooth!==g.t)return;
      if(g.moved && (Math.abs(y)<12 || Math.abs(y)<Math.abs(x)))return hint();
      activate(g.t,g.moved?(y>0?'down':'up'):null);
    } else if(g.kind==='mug'){
      chooseCup();
      if(g.moved && tooth)rinse(tooth);
    } else if(!g.moved)hint();
    else if(hit?.closest('#brushPaste'))paste();
    else if(tooth)foam(tooth);
  }
  for (const el of [teeth,$('brushTool'),cup]) {
    el.onpointerdown=begin;
    el.onpointermove=move;
    el.onpointerup=el.onpointercancel=el.onlostpointercapture=stop;
  }
  teeth.onclick=e=>{if(e.detail===0)activate(e.target.closest('.brush-tooth'))};
  $('brushTool').onclick=e=>{if(e.detail===0)hint()};
  cup.onclick=e=>{if(e.detail===0)chooseCup()};
  $('brushPaste').onclick=paste;
  $('brushDemo').onclick=()=>selected?foam(selected,'up'):hint();
  $('brushRetry').onclick=()=>{
    if (selected) foam(selected,'down');
    else if (performance.now()-lastChoice>650) start();
  };
  $('brushContinue').onclick=()=>{brushStage=brushStage%8+1;start()};
  $('brushAgain').onclick=()=>start();
  $('brushMode').onclick=()=>{game.classList.add('show');brushStage=1;start()};
  window.addEventListener('pagehide',()=>{stop();clearGhost()});
  function start() {
    stop();
    clearGhost();
    select(null);
    LifePath.enter('brush',brushStage);
    resultOpen(false);
    $('brushStage').textContent='단계 '+brushStage;
    $('brushAnimalName').textContent=friends[brushStage-1];
    $('brushAnimalEmoji').innerHTML='<img alt="'+friends[brushStage-1]+'" src="assets/clinic/face'+faces[brushStage-1]+'.webp"><img id="clinicEyes" alt="" src="assets/clinic/eyes.webp">';
    brushLoaded=false;
    cup.ariaPressed='false';
    helped=false;
    visit=0;
    columns=Math.min(5,brushStage+2);
    total=Math.min(Garden.easy?4:columns*2-1,2+Math.floor((brushStage-1)*1.35));
    teeth.style.setProperty('--tooth-cols',columns);
    const stains=new Set();
    if(brushStage>=4) {
      for(let i=0;i<(brushStage===8?total:2);i++) {
        let n;
        do { n=(i%2)*columns+Math.floor(Math.random()*columns) } while(stains.has(n));
        stains.add(n);
      }
    }
    while(stains.size<total)stains.add(Math.floor(Math.random()*columns*2));
    teeth.innerHTML=Array.from({length:columns*2},(_,i)=>'<button type="button" class="brush-tooth '+(stains.has(i)?'rotten':'')+'" data-tooth="'+i+'"></button>').join('');
    paint();
  }
  return start;
})();
