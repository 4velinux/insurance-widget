// 100 BPM. Each shot specifies film beats, loop beats, and separate short copy.
const scenes = [
  ['hook',6,5,'logos','Insurance Card Widget','Car broke down?|*Who do I call?*',
    'And what’s my policy number?', 'And what’s my policy number?'],
  ['search',5,0,'find','Six months of email','Where’s that|*policy PDF?*',
    'Two numbers, buried in your inbox.'],
  ['answer',7,6,'view','Roadside assistance','Keep both|*on one card.*',
    'The number to call and the policy number to read out.', 'Your roadside line and your policy number.'],
  ['send',8,0,'logos','Before you drive','Ask Claude|*at home.*',
    'Type only what you need. Claude processes your messages in the cloud.'],
  ['review',9,6,'privacy','Privacy and permissions','One *review*|before setup.',
    'Anyone who sees the screen can read your number. You can mask it or leave it off.',
    'Check the fields and lookup permissions together.'],
  ['check',8,0,'checked','Optional public lookup','Check the|*roadside line.*',
    'Compare the official listing with your policy. Leave unverified numbers off.'],
  ['chat',7,5,'message','Support options','*Messaging*|comes first.',
    'When verified chat is available, it gets the bright button.', 'Verified chat gets the bright button.'],
  ['pin',7,0,'device','Before you leave','Pin your|*private card.*',
    'Check that the full policy number and roadside line fit together.'],
  ['help',9,5,'view','At the roadside','“My policy|*number is…*”',
    'Dial your verified line. Read your policy number to the operator.',
    'Use your own verified line.'],
  ['close',9,3,'logos','Insurance Card Widget','Two numbers.|*One card.*',
    'Make yours in Claude before your next drive.']
];
const $ = selector => document.querySelector(selector);
const all = selector => [...document.querySelectorAll(selector)];
const template = id => $('#' + id).innerHTML;
const clamp = n => Math.max(0, Math.min(1, n));
const ease = n => 1 - (1 - clamp(n)) ** 4;
const progress = (t, start, length) => ease((t-start)/length);
const pose = (el, transform, opacity=1) => Object.assign(el.style, {transform, opacity});
const move = (x,y,scale=1) => `translate(${x}px,${y}px) scale(${scale})`;
const pop = u => 1 - (1-clamp(u))**2 * (1 - 3.5*clamp(u));
let sequence, loop, current, last;

function setup(short) {
  current = last = null;
  loop = short;
  let time = 0;
  sequence = scenes.filter(s => s[short ? 2 : 1]).map(s => {
    const start = time;
    time += s[short ? 2 : 1] * 0.6;
    return {s, start, end:time};
  });
  return time;
}
function samples() {
  return sequence.map(({start,end}) => end - .36);
}

function build({s}) {
  const [art,,,icon,label,title,sub,quick] = loop && s[0]==='close' ? scenes[0] : s;
  $('.copy .badge').innerHTML = (icon === 'logos' ? template(icon) :
    '<i class="pb-icon-tile">'+template(icon)+'</i>') + label;
  $('.title').innerHTML = title.replace('|','<br>').replace(/\*(.*?)\*/, '<mark class="pb-swipe">$1</mark>');
  $('.sub').textContent = loop ? quick : sub;
  $('footer b').textContent = 'Design preview';
  const step = ['send','review','check','chat','pin'].indexOf(art);
  $('#track').innerHTML = step < 0 || loop ? '' : [0,1,2,3,4].map(n => `<i class="${n<=step?'done':''}"></i>`).join('');
  if (step>=0 && !loop) $('footer b').textContent = 'Step '+(step+1)+' of 5';
  const scene = ['hook','chat','close'].includes(art) ? 'card' : ['answer','help'].includes(art) ? 'pair' : art;
  $('.art').innerHTML = template(scene);
  if (art === 'search') {
    const items = ['Inbox','Payment receipt','Old policy.pdf','Renewal reminder','Quote.pdf','Your coverage',
      'Annual statement','Last year’s policy.pdf','Renewal notice','Policy.pdf','Payment reminder','Receipt.pdf'];
    $('#mail').innerHTML = items.map(x=>`<div class="row">${template(x.endsWith('pdf')?'file':'message')}${x}</div>`).join('');
  }
  if (art==='chat') $('.art').insertAdjacentHTML('beforeend','<i class="chat-ring"></i>');
  if (art==='review') for (const row of all('.row')) row.insertAdjacentHTML('beforeend',template('tick'));
}

async function seek(time) {
  const scene = sequence.find(({end})=>time<end-1e-6) || sequence.at(-1);
  const t = time-scene.start, left=scene.end-time, duration=scene.end-scene.start;
  const art = scene.s[0], first = scene===sequence[0], end = scene===sequence.at(-1);
  const settled = {hook:2.4,search:duration,answer:2.8,send:2.6,review:3.6,check:2.1,
    chat:2.5,pin:2.2,help:3.4,close:loop?1:3.4};
  const state = [scene.start, Math.min(t,settled[art]), Math.min(left,.4)].map(n=>n.toFixed(5)).join('/');
  if (last===state) return false;
  last = state;
  if (current!==scene) {
    build(scene); current=scene;
    await Promise.all([...document.images].map(img=>img.decode()));
  }
  const enter = first ? 1 : progress(t,0,.49);
  const exit = end ? 0 : clamp(1-left/(loop ? .2 : .34))**3;
  pose($('.copy'),move(0,45*(1-enter)-42*exit), (1-exit)*(.35+.65*enter));
  pose($('.art'),`rotateX(${-44*(1-enter)-46*exit}deg) `+move(0,0,1-.08*(1-enter)-.07*exit),
    (1-exit)*(.38+.62*enter));
  const mark = $('.pb-swipe');
  mark.style.backgroundSize = (first ? 100 : 100*progress(t,.08,.73))+'% 100%';
  mark.style.backgroundRepeat = 'no-repeat';
  const reveal = first && loop ? 1 : progress(t,first ? .46 : .18,.55);
  pose($('.sub'),move(0,36*(1-reveal)),reveal);
  if ($('.card')) {
    const lift = end && loop ? 0 : Math.sin(Math.PI*clamp((t-.12)/(end?3:2.2)));
    const scale = 1+.034*lift;
    pose($('.card'),move(0,-8*lift,scale));
  }
  if (art==='search') {
    const f = t/duration;
    $('#query span').textContent = (f<.47?'insurance':'policy.pdf').slice(0,Math.ceil(10*clamp((f<.47?f:f-.47)/.21)));
    const scroll = 315*progress(f,.03,.3)+636*progress(f,.43,.38);
    pose($('#mail'),move(0,-scroll));
    all('#mail .row').forEach((el,i)=>el.classList.toggle('target', i===(f<.4?4:9) && f>.17));
  } else {
    all('.row').forEach((el,i)=>{
      const p = progress(t,art==='send'?1.6:.06+i*(loop ? .16:.34),.55);
      pose(el,`rotateX(${-78*(1-p)}deg) `+move(0,-16*(1-p),.94+.06*p),p);
    });
  }
  if (art==='send') {
    const f = progress(t,.24,.72);
    pose($('.quote'),move(32*(1-f),72*(1-f),.93+.07*f),f);
  }
  if (art==='chat') {
    const ring = $('.chat-ring');
    const p = progress(t,.74,.52);
    pose(ring,move(0,0,1.22-.22*p),p*(1-progress(t,2,.47)));
  }
  if (art==='review') all('.tick').forEach((el,i)=>{
    const p = (t-(loop ? .68:1.26)-i*(loop ? .35:.48))/.32;
    pose(el,`scale(${pop(p)})`,clamp(p*4));
  });
  if (art==='help' || art==='answer') all('.row').forEach((el,i)=>{
    const start = i ? (loop?1.46:art==='answer'?2:2.6) : .6;
    const p = progress(t,start,.5);
    el.classList.toggle('selected',t>=start && (i===1 || art==='answer' || t<(loop?1.46:2.6)));
    el.style.scale=1+.036*Math.sin(Math.PI*p);
  });
  return true;
}

async function still(name) {
  if (name==='types') {
    const labels = ['Car','Health','Travel','Home and contents','Personal accident','Life','Motorbike',
      'Pet','Business','Group health','Critical illness','Compulsory motor','Device','Savings or annuity','Other'];
    const keys = 'motor health travel home other life motorcycle pet business health health motor other life other'.split(' ');
    document.body.innerHTML = '<div id="types">'+labels.map((label,i)=>
      `<div class="type" style="background:${palettes[keys[i]][0]}"><img src="${keys[i]}.png"><span>${label}</span></div>`).join('')+'</div>';
  } else {
    build(sequence.find(({s})=>s[0]===(name==='tap'?'chat':'close')));
    $('footer b').textContent='Design preview';
    $('#track').replaceChildren();
    $('.chat-ring')?.remove();
    if(name==='hero') $('.sub').textContent='Keep your roadside line and policy number together on your Home Screen.';
    else $('.sub').textContent='Verified chat gets the bright button. Other actions depend on your device.';
  }
  await Promise.all([...document.images].map(img=>img.decode()));
  await document.fonts.ready;
}
