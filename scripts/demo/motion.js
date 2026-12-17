// Times are beats at 100 BPM. The loop uses the same artwork with shorter copy.
const scenes = [
  // art, beats (film, loop), icon, label, heading, instruction, loop instruction
  ['hero', 5, 3, 'logos', 'Insurance card widget', 'Your due date,|*at a glance.*',
    'When’s your next payment?', 'When’s your next payment?'],
  ['search', 5, 3, 'find', 'The old way', 'Which email?|*Which PDF?*',
    'You just need the date.', ''],
  ['choose', 7, 3, 'device', 'Before you share', 'Choose|*your phone.*',
    'Anyone who sees the screen can read your card. Android launchers can access it too.', 'Others can read your screen.'],
  ['redact', 7, 0, 'privacy', 'Protect your details', 'Remove|*private data.*',
    'Permanently remove IDs and medical details, or type just a label and date.'],
  ['send', 8, 4, 'logos', 'Claude app', 'Share a|*redacted copy.*',
    'Claude processes it in the cloud. Widgets require an eligible plan.',
    'Claude uses the cloud. Eligible plan required.'],
  ['details', 8, 4, 'confirm', 'First check', 'Approve the|*card details.*',
    'Check each field against your policy. “Yes, show •••789 on my Home Screen only.”', '“Yes, show •••789 on my Home Screen only.”'],
  ['consent', 7, 4, 'checked', 'Optional contacts', 'Allow a|*public search?*',
    'Share only the insurer, country and service for this lookup.', 'Search only if you agree.'],
  ['contacts', 8, 3, 'checked', 'Second check', 'Confirm the|*official site.*',
    'Check the domain before you approve a site, or confirm no contacts.', 'Check the domain first.'],
  ['install', 8, 4, 'device', 'Android example', 'Add the|*widget.*',
    'In your Claude chat, allow access only if you expect it.', 'Allow only expected access.'],
  ['date', 6, 0, 'view', 'Your next payment', 'Due on|*29 December.*',
    'See what you paid and when your cover ends, too.'],
  ['hero', 6, 2, 'logos', 'Insurance card widget', 'Your due date,|*at a glance.*',
    'Turn any policy into your own card with Claude.', 'When’s your next payment?']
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
  const [art,,,icon,label,title,sub,quick] = s;
  $('.copy .badge').innerHTML = (icon === 'logos' ? template(icon) :
    '<i class="pb-icon-tile">'+template(icon)+'</i>') + label;
  $('.title').innerHTML = title.replace('|','<br>').replace(/\*(.*?)\*/, '<mark class="pb-swipe">$1</mark>');
  $('.sub').textContent = loop ? quick : sub;
  $('footer b').textContent = 'Design preview';
  const step = ['choose','send','details','consent','contacts','install'].indexOf(art);
  $('#track').innerHTML = step < 0 ? '' : [0,1,2,3,4,5].map(n => `<i class="${n<=step?'done':''}"></i>`).join('');
  if (art==='redact') $('footer b').textContent = 'Before uploading';
  if (step>=0) $('footer b').textContent = 'Step '+(step+1)+' of 6';
  const card = template('card');
  $('.art').innerHTML = art === 'hero' ? card :
    art==='date' ? '<div id="zoom">'+card+'</div>' : template(art);
  if (art === 'search') {
    const items = ['Inbox','Payment receipt','Old policy.pdf','Renewal reminder','Quote.pdf','Your coverage',
      'Annual statement','Last year’s policy.pdf','Renewal notice','Policy.pdf','Payment reminder','Receipt.pdf'];
    $('#mail').innerHTML = items.map(x=>`<div class="row">${template(x.endsWith('pdf')?'file':'message')}${x}</div>`).join('');
  }
  if (['details','contacts','choose','consent'].includes(art)) {
    const rows = all('.row');
    for (const row of (['choose','consent'].includes(art) ? rows.slice(-1) : rows)) row.insertAdjacentHTML('beforeend',template('tick'));
  }
  if (['choose','consent'].includes(art)) $('.pick').insertAdjacentHTML('beforeend',template('cursor'));
  if (art === 'install') $('.phone').insertAdjacentHTML('beforeend','<div class="mini">'+card+'</div>');
  if (art === 'date') {
    const facts = $('.facts').cloneNode(true);
    facts.classList.add('focus');
    $('#zoom').append(facts);
  }

}

function seek(time) {
  const scene = sequence.find(({end})=>time<end) || sequence.at(-1);
  const t = time-scene.start, left=scene.end-time, duration=scene.end-scene.start;
  const art = scene.s[0], first = scene===sequence[0], end = scene===sequence.at(-1);
  // Skip identical read-hold captures, never skip an animated frame.
  const settled = {hero:1.2, search:duration, redact:1.9, send:2.65, details:3.5,
    contacts:2.55, consent:2.55, choose:2.55, install:3.55, date:1.55};
  const state = [scene.start, Math.min(t,settled[art]), Math.min(left,.4)]
    .map(n=>n.toFixed(5)).join('/');
  if (last===state) return false;
  last = state;
  if (current!==scene) {build(scene); current=scene;}
  const enter = first ? 1 : progress(t,0,.44);
  const exit = end ? 0 : clamp(1-left/(loop ? 0.2 : .33))**3;
  pose($('.copy'),move(0,42*(1-enter)-45*exit), (1-exit)*(.25+.75*enter));
  pose($('.art'),`rotateX(${-42*(1-enter)-48*exit}deg) `+move(0,0,1-.09*(1-enter)-.08*exit),
    (1-exit)*(.3+.7*enter));
  const reveal = first && loop ? 1 : progress(t,first ? 0.42 : .18,.52);
  pose($('.sub'),move(0,36*(1-reveal)),reveal);
  if (art==='hero') {
    const settle = first && !loop ? 1-.55*Math.sin(Math.PI*clamp(t/.84)) : 1;
    pose($('.card'),move(0,0,1+.055*(1-settle))+` rotate(${-1.2*(1-settle)}deg)`);
  }
  if (art==='search') {
    const f = t/duration;
    $('#query span').textContent = (f<.47?'insurance':'policy.pdf').slice(0,Math.ceil(10*clamp((f<.47?f:f-.47)/.21)));
    const scroll = 315*progress(f,.03,.3)+636*progress(f,.43,.38);
    pose($('#mail'),move(0,-scroll));
    all('#mail .row').forEach((el,i)=>el.classList.toggle('target', i===(f<.4?4:9) && f>.17));
  }
  if (art==='redact') all('.redact').forEach((el,i)=>pose(el,`scaleX(${progress(t,.4+i*.48,.46)})`));
  if (art==='send') {
    const f = progress(t,loop ? 0.54 : .92,.66);
    pose($('.quote'),move(32*(1-f),72*(1-f),.93+.07*f),f);
    const sent = progress(t,loop ? 0.85 : 1.9,.58);
    pose($('.art .badge'),move(0,-45*(1-sent)),sent);
    pose($('.art .row'),move(0,0,1-.04*Math.sin(Math.PI*sent)));
  }
  if (['details','contacts','install','redact','choose','consent'].includes(art)) {
    all('.row').forEach((el,i)=>{
      const p = progress(t,.05+i*(loop ? 0.105 : .22),.47);
      pose(el,`rotateX(${-78*(1-p)}deg) `+move(0,-16*(1-p),.94+.06*p),p);
    });
  }
  if (['details','contacts'].includes(art)) all('.tick').forEach((el,i)=>{
    const p = (t-(loop ? 0.58 : 1.05)-i*(loop ? 0.29 : .59))/.3;
    pose(el,`scale(${pop(p)})`,clamp(p*4));
  });
  if (art==='contacts') {
    const approved = progress(t,loop ? .85 : 1.8,.58);
    pose($('.quote'),move(0,40*(1-approved)),approved);
  }
  if (art==='choose' || art==='consent') {
    const click = loop ? 0.96 : 1.92;
    const p = progress(t,click-.62,.62);
    const down = Math.sin(Math.PI*clamp((t-click+.12)/.28));
    pose($('.cursor'),move(760-194*p,40+244*p,1-.26*down),p*(1-progress(t,click+.23,.32)));
    const row = all('.row').at(-1);
    row.classList.toggle('selected',t>=click);
    if (p>.95) pose(row,`scale(${1-.045*down})`);
    pose($('.tick'),`scale(${pop((t-click)/.3)})`);
  }
  if (art==='install') {
    const drop = loop?1.45:2.7;
    const f = progress(t,drop,.68);
    pose($('.mini'),move(0,-120*(1-f),.437*(.83+.17*pop((t-drop)/.65))),f);

    pose($('.phone'),move(0,0,1+.035*Math.sin(Math.PI*clamp((t-drop-.3)/.47))));
  }
  if (art==='date') {
    const f = progress(t,.28,1.1);
    pose($('.card'),move(0,-58*f,1-.08*f),1-f);
    pose($('.focus'),move(0,82*(1-f),1+.21*f),f);
  }
  return true;
}

// Independent examples from the original stills, as of 17 December 2026.
function example(style, label, days, date, paid, extra, value) {
  const wrapper = document.createElement('div');
  wrapper.innerHTML = template('card');
  const card = wrapper.querySelector('.card');
  card.classList.add(style,'simple');
  card.querySelector('.symbol').src = style+'.png';
  card.querySelector('.product').textContent = label;
  card.querySelector('.days').innerHTML = '<strong class="t-num">'+days+'</strong> days';
  card.querySelector('.status').textContent = 'Cover ends in';
  card.querySelector('.summary').append(card.querySelector('.days'));
  card.querySelector('.actions').remove();
  card.querySelector('.facts').innerHTML =
    '<div><small>Cover until</small>'+date+'</div>'+
    '<div><small>Amount paid</small>'+paid+'</div>'+
    '<div><small>'+extra+'</small>'+value+'</div>';
  return card.outerHTML;
}

async function still(name) {
  const travel = example('travel','Travel',7,'24 Dec 2026','฿1,290','Destination','Japan');
  const home = example('home','Home',45,'31 Jan 2027','฿4,650','Property','Apartment');
  if (name==='types') {
    const names = ['Health','Group health','Critical illness','Personal accident','Life','Savings and annuity','Car',
      'Compulsory motor','Motorbike','Travel','Home','Pet','Device','Anything else'];
    const art = new Image();
    art.src = 'type-art.png';
    await art.decode();
    document.body.innerHTML = '<div id="types">'+names.map((label,i)=>{
      const x = 48 + (i%7)*266, y = 48 + Math.floor(i/7)*246;
      return `<div class="type"><div style="background-position:-${x}px -${y}px"></div><span>${label}</span></div>`;
    }).join('')+'</div>';
  } else if (name==='cards') {
    document.body.innerHTML = '<div id="gallery"><div class="caption">Home screen examples · Sample data</div>'+
      [travel,template('card'),home].map(s=>'<div class="holder">'+s+'</div>').join('')+
      '<div class="caption">17 December 2026</div></div>';
  } else {
    build(sequence.find(({s})=>s[0]===(name==='tap'?'contacts':'hero')));
    if (name==='hero') {
      $('.art').classList.add('stack');
      $('.art').innerHTML = travel+home+template('card');
      $('.sub').textContent = 'Turn any policy into your own home screen card with Claude.';
    } else {
        $('.title').innerHTML = 'Your contacts, <br><mark class="pb-swipe">your choice.</mark>';
      $('.sub').textContent = 'Allow a public lookup or skip it. Check the official site before you approve a link.';
      $('footer b').textContent = 'Optional website';
      $('#track').replaceChildren();
    }
  }
  await Promise.all([...document.images].map(img=>img.decode()));
  await document.fonts.ready;
}
