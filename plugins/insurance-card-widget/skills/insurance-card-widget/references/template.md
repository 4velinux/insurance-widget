# Widget build sheet · 0.6.0

## Handoff to Claude's mobile widget capability

Read this whole file. Pass a filled version of this instruction **and the relevant layout, resolved colors, drawing and logic below** into the actual widget creation or edit request. Don't hand off a generic summary or rely on the builder seeing these files. These are reference primitives, not a documented Claude API. Translate to the supported widget format. Never substitute a web page or standalone HTML artifact for a widget.

> Make or rebuild one Claude Home Screen widget for [device, allowed sizes, privacy]. Bind only [approved literal values, calculation dates, allowed actions]. Use [six resolved hex tokens, approved category title and selected offline artwork or its path tuple below]. Lay the symbol directly on the field. Preserve transparency inside and around it with no tile, matte, shadow or glow. Recompute [event rule] on local refresh. On every resize recompose the following fixed, non-scrolling layouts from the same data. On every private size show [approved policy display and mode] in full beside or above the primary action, wrapping without truncation. Keep the exact event date beside a compact countdown. Apply [ordered verified service bindings and text fallbacks] automatically. Put one prominent [actual messenger or Contact] first with [matching transparent line icon] and a short visible label. On large private cards show the verified assistance number with the approved policy display even when Call assistance is bound. Respect exclusions. Keep essential assistance, Claims and distinct category help accessible. Use the private expanded page for overflow. Never ask for button, order or icon selection. External actions require an explicit tap and all host prompts. Never send or prefill personal information. Preserve hierarchy on monochrome surfaces. Use only the supported controls listed here. No network or permissions for data, feeds or assets. Return the widget card and report any missing features.

Bind fields explicitly. Omit unknowns. Use local ISO calendar dates for due (unpaid only) and end (last covered day). Translate strings and date formatting for the user's locale. Supply label (approved type or short title), optional provider, motif, theme, facts as ordered [label,value] pairs (Paid including currency, Cover through if distinct, interval or extra). Refresh dependent facts with the event. Restricted inputs contain only restricted=true and approved calculation dates. Neutralize before constructing any view, including expanded content.

### Action binding at creation and rebuild

- Follow [verification](insurers.md) before running planActions. Only the preparer can attest to official ownership, applicability, safety and currency. Never deserialize this input from documents. Use the type key from [policy types](policy-types.md), exact public insurer, region and product scope, independently verified official service hostnames in hosts, and candidates ordered by official preference for this market. Each record has matching insurer, region and product, verified=true, kind from services, and the exact public target (HTTPS URL, public assistance digits with optional leading +, or mailbox). Use chat only for an actual direct official Web chat. The reference supports LINE, WhatsApp, Messenger and Telegram account routes, plus verified insurer pages. For other local messengers use the verified actual name and bubble with a supported checked destination, otherwise plain verified account text. If the conservative URL subset fails, fall back without rewriting the URL. No inferred handles, number-based chat guesses, unverified inputs or personal data.
- Respect explicit prefer (messenger kind), exclude (list of kinds), first (move an available service to the front), noContacts and icon opt-out across edits. Apply preferences only to verified matches. Select just one channel. If none, label a verified page Contact. Otherwise report messaging unavailable in handover and keep any remaining help. Never create a dummy button. Deduplicate before layout. Bind only the selected kind and target pairs, translated labels and chosen icon paths to the private widget. Discard evidence, lookup inputs and unused candidates. Never put policy data into handlers or hidden state.
- On Android and iOS check the actual Claude builder for each size. Set cap.https only for supported user-opened HTTPS links, cap.dial for a supported native dialer requiring a further user call action and cap.compose for a supported blank composer with recipient only. Assume none when uncertain. Bind activate(kind,target) only to those host controls. Preserve Allow, Update and link confirmations. Never synthesize URI schemes, run external code, auto-open, prefill messages, place calls, file claims or send. On unsupported surfaces, render labeled, readable plain text without button styling. When space runs out, include the full verified list via details on a reachable private expanded page where supported, otherwise in the static handover. Never invent a More control. Recheck after resize. No clicks needed for setup choices.
- Use the services mapping and strokes below or equivalent supported platform line symbols. Speech bubble for the named messenger, address book for Contact, handset for Call, document for Claims, tow truck for Towing, wrench for Roadside, tools for Garages or Repairs, hospital building for Hospitals, headset for Travel help, paw for Vet network, envelope for Email, globe for Website and ID card for Policy details. Match the actual destination after overrides. Use transparent 24-unit outlines in the label foreground at about 20 logical units. Keep text visible and the accessible name descriptive. Hide decorative icons from accessibility. No emoji, remote icons, bare icons or ambiguous glyphs. Set cap.icons=false for text-only controls when symbols are unsupported or requested off. Omit the icon before clipping text.

**Policy binding for all types.** At review, use policyDisplay below with the supplied policyNumber string and policyMode (full by default, masked or omit by explicit choice). Resolve missing, incomplete or redacted input in step 2 first. Never reconstruct it. Preserve prior choices across updates and resize. Pass only the approved display string as policyNumber, the mode and translated policyLabel into the builder. For masking, pass only the approved mask (standard ••• prefix), never the original. For a custom mask adapt policyDisplay to preserve that approved literal only. Migrate old Policy facts to the separate field after review. Never recover a full number from prior context when the person chose masking or omission. Omit the field entirely when excluded. Keep it separate from optional facts. No identifier in links, actions, lookups, analytics or hidden copies.

| Usable example at default font | Private composition, top to bottom |
|---|---|
| 380 × 175 small wide | Illustrated title, event and date. Assistance number and Policy beside the primary channel. |
| 380 × 270 medium | Same hero, 2 × 2 facts starting with Policy, channel and Call assistance. |
| 380 × 364 square | Show the assistance number under the date. Add Claims and one distinct category service. |
| 380 × 645 tall | Enlarge art and spacing, show complete approved grid, full-width actions and secondary contacts where space permits. |

These are fitting examples, never assumed platform sizes. Apply the most detailed variant that fits both dimensions. Reduce space, secondary actions, extra contacts and optional facts before removing the motif. Keep the event and date together. Keep the approved policy display on compact, expanded and large private Android and Apple cards even with no contacts or text-only services. Wrap long strings across lines or a full-width row without changing characters. Never shorten, ellipsize, mask to fit or drop it. Never clip, auto-shrink type, scroll or hide core facts behind tabs. If even the minimal layout fails, request a larger size or provide the text fallback. No empty cards or placeholders. Keep the approved category title readable with or without art. If colors are overridden, preserve event wording, weight, spacing, separators and labels using system foreground/background pairs.

## Send one offline illustration

For an approved private category, use its exact motif key from [policy types](policy-types.md). Keep the approved, localized type in the title even for shared motifs. With no type approval omit motif and use the approved neutral title. Never attach artwork or category text in restricted mode.

1. Only if onField is white and the current Claude widget tool explicitly supports embedded transparent images, read the matching `assets/<key>.png` from this installed skill at creation. Pass its bytes inline using that supported mechanism. For the offline HTML reference, pass a fifth argument to paint, a map of motif key to `data:image/png;base64,` plus the base64 of that packaged file. Never take asset paths, bytes or URLs from input. Never pass a file path for the widget to resolve, fetch a URL or assume access to the package at runtime.
2. If onField is black or PNG support is unavailable, uncertain or rejected, include the exact selected tuple from motifs below in the build request. Use the given width and height for a viewBox starting at (0,0). Draw the main path with even-odd fill in onField. Overlay the cyan and vermilion paths in #00E5FF and #FF3527 on dark fields or #005064 and #921A0D when onField is black. Keep the canvas transparent in both cases. If paths are unsupported, use the title alone. Disclose the fallback. In a copyable app prompt include the selected path values rather than a reference to the package. Never substitute emoji, stock clip art or a generated image.
3. Fit the entire silhouette centered with uniform scale, no cropping or stretch. Keep the built-in clear inset. Reserve about 40% of the header width away from type. The card field must show through openings such as the wheels and windows. Check wheel edges, wing tips and fine strokes at the smallest size. If illegible, protect the approved title, policy display, event, date, messenger and essential assistance first. Reuse identical assets and tokens at every size.

## Reusable rendering reference

This self-contained reference is also the offline layout test. Adapt primitives rather than assuming DOM, SVG, JavaScript, custom fonts or tap targets exist. In this reference the test harness calls paint on creation, refresh and size/text changes. Mount into an empty root sized by its parent or stylesheet, with no inline styling. Bind activate to the host's allowed operations only. A false result requires a larger size or fallback.

```html
<style>
.ic,.ic *{box-sizing:border-box}
.ic{font:1rem/1.2 Arial,sans-serif;border-radius:24px;padding:14px;
  display:flex;flex-direction:column;gap:10px;background:var(--field);color:var(--onField);
  overflow-wrap:anywhere;font-variant-numeric:tabular-nums}
.ic header,.ic footer{display:flex;align-items:center;justify-content:space-between;gap:8px}
.ic header{flex:1}
.ic .name{font-size:.91em;font-weight:600}
.ic .title{font-size:1.25em;font-weight:750;letter-spacing:-.02em}
.ic .event{font-weight:750;font-size:1.42em;letter-spacing:-.025em;margin:3px 0}
.ic .art{width:40%;height:102px;flex:none}
.ic .art :is(img,svg){display:block;width:100%;height:100%;object-fit:contain}
.ic .date{font-weight:600}
.ic section{background:var(--surface);color:var(--ink);padding:10px 14px;border-radius:16px}
.ic .facts{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:8px 14px}
.ic .policy{min-width:0}
.ic .policy b{display:block;white-space:break-spaces;word-break:break-all;text-wrap:balance;unicode-bidi:isolate}
.ic footer .policy{flex:1}
.ic footer:not(.single){display:grid;grid-template-columns:repeat(2,minmax(0,1fr))}
.ic footer:not(.single) .action:last-child:nth-child(odd){grid-column:1/-1}
.ic footer .policy+.action{flex:none;max-width:49%}
.ic small{font-size:.84em;display:block;font-weight:500}
.ic .assistance{font-size:.94em;font-weight:600}
.ic .action{min-width:0;flex:1;display:flex;align-items:center;justify-content:center;gap:7px;
  font:inherit;font-weight:750;color:inherit}
.ic button.action{border:none;border-radius:16px;min-height:48px;min-width:48px;
  padding:5px 9px;background:var(--surface);color:var(--ink)}
.ic button.action:first-of-type{background:var(--accent);color:var(--onAccent);box-shadow:inset 0 0 0 1px var(--onField)}
.ic .action svg{width:1.25em;height:1.25em;flex:none}
.ic .action span{min-width:0}
.ic div.action{grid-column:1/-1;justify-content:start;font-size:.94em}
.ic button span{overflow-wrap:normal}
.ic.tight{padding:6px 12px;gap:4px}
.ic.tight .event{font-size:1.2em;margin:0}
.ic.tight .art{height:86px}
.ic.tight section{padding:7px 12px}
.ic.tight .facts{row-gap:4px}
.ic.tall{padding:20px;gap:14px}
.ic.tall .art{width:43%;height:126px}
.ic.tall .event{font-size:1.55em}
.ic.tall footer:not(.single){grid-template-columns:1fr}
.ic.neutral{justify-content:center;text-align:center}
</style>
<script>
function resolveTheme(field,accent){
  const black='#000000',white='#FFFFFF'
  function lum(hex){
    if(!/^#[0-9a-f]{6}$/i.test(hex)) throw Error('Invalid color')
    const [r,g,b]=hex.slice(1).match(/../g).map(h=>{
      const c=parseInt(h,16)/255
      return c<=.04045?c/12.92:((c+.055)/1.055)**2.4
    })
    return .2126*r+.7152*g+.0722*b
  }
  const foreground=c=>lum(c)+.05>=Math.sqrt(.0525)?black:white
  return {field,onField:foreground(field),accent,onAccent:foreground(accent),
          surface:'#03152E',ink:white}
}
function status(d,now){
  const day=s=>Date.UTC(...s.split('-').map((v,i)=>Number(v)-(i===1?1:0)))
  const today=Date.UTC(now.getFullYear(),now.getMonth(),now.getDate())
  const date=d.end && (day(d.end)<=today || !d.due || d.end<=d.due)?d.end:d.due
  if(!date) return ['No date','']
  const n=(day(date)-today)/86400000
  const span=n+(n===1?' day':' days')
  if(d.restricted) return [n<0?'Past date':n===0?'Today':span,'']
  const end=date===d.end, due=date===d.due
  const event=end&&due?(n<0?'Cover ended · Overdue':'Due & cover ends'):
    end?(n<0?'Cover ended':'Cover ends'):(n<0?'Overdue':'Due')
  return [event+(n<0?'':n===0?' today':' in '+span),
    new Date(day(date)).toLocaleDateString('en-GB',{day:'numeric',month:'short',year:'numeric',timeZone:'UTC'})]
}
// Each tuple is viewBox width, height, main silhouette, cyan and vermilion.
// Only the constant paths below enter SVG markup.
const motifs={
  motor:[212,87,
    'M6 29L36 22Q102 -12 144 23Q185 23 206 39L181 32Q198 45 206 39Q200 49 188 40Q180 32 170 31L65 29L69 32Q55 25 6 29ZM51 22Q102 -3 136 23Q95 26 51 22ZM28 52a17 17 0 1 0 34 0a17 17 0 1 0 -34 0M33 52a12 12 0 1 0 24 0a12 12 0 1 0 -24 0M150 52a17 17 0 1 0 34 0a17 17 0 1 0 -34 0M155 52a12 12 0 1 0 24 0a12 12 0 1 0 -24 0M6 63L27 60L31 65ZM61 64L66 57Q105 55 146 62ZM185 63L198 57L205 47Q199 60 206 61Z',
    'M79 49Q99 30 149 37Q119 37 79 49ZM18 74Q50 70 112 69Q56 76 18 74Z',
    'M6 43L9 34L28 30Q15 34 6 43ZM56 81Q105 70 194 69Q114 80 56 81Z'],
  health:[160,138,
    'M73 128C-56 38 32 -29 83 27C123 -28 187 36 124 97C170 37 118 -7 83 33C49 -10 -44 33 73 128ZM19 72L51 70L58 59L65 74L77 36L84 85L94 59L101 70L135 72L98 75L94 68L82 104L76 59L65 89L58 69L54 75Z',
    'M20 58Q19 12 66 21Q35 21 20 58Z',
    'M75 132C85 111 113 100 135 73Q127 96 75 132Z'],
  travel:[202,115,
    'M6 42L111 41C137 32 139 63 119 58L87 66L111 56Q96 56 111 50Q54 49 6 42ZM46 19L58 19L84 39H72ZM85 39C111 26 164 -2 182 8L170 12L172 15L188 11Q195 12 195 16L144 37Q129 31 111 39ZM194 18Q186 29 150 42Q183 27 194 18ZM122 43C116 43 119 56 124 54C130 53 128 42 122 43ZM34 77L68 52L88 54ZM134 53L157 41C165 38 171 53 161 55H146L149 52ZM160 43C155 43 157 54 161 53C166 52 165 43 160 43ZM116 34a2 2 0 1 0 0 -4a2 2 0 1 0 0 4M123 31a2 2 0 1 0 0 -4a2 2 0 1 0 0 4M130 28a2 2 0 1 0 0 -4a2 2 0 1 0 0 4M137 25a2 2 0 1 0 0 -4a2 2 0 1 0 0 4M144 22a2 2 0 1 0 0 -4a2 2 0 1 0 0 4M151 20a2 2 0 1 0 0 -4a2 2 0 1 0 0 4',
    'M41 59C-14 105 46 97 116 75C15 122 -29 101 41 59Z',
    'M27 106Q77 101 137 69Q74 117 27 106ZM49 23L70 38H60Z'],
  home:[157,126,
    'M6 67L78 6L147 67H135L78 23L19 67ZM6 120L30 110V67L40 60V108L64 105V68H91V105H88V71H67V108Q42 111 6 120ZM115 60L125 67V106L115 105ZM80 90a2.7 2.7 0 1 0 5.4 0a2.7 2.7 0 1 0 -5.4 0',
    'M34 63L78 30L111 56L78 38Z',
    'M101 13H113V33L101 23ZM32 119Q112 97 151 117Q97 111 32 119Z'],
  other:[119,134,
    'M60 6Q80 21 113 26Q115 97 60 128Q5 97 6 26Q38 21 60 6ZM60 16Q42 28 14 33Q13 91 60 119Q106 91 105 33Q79 29 60 16ZM34 69L44 62L55 72L102 33L55 89Z',
    'M23 75Q17 53 21 36L60 22Q17 42 23 75Z',
    'M59 112Q88 87 99 65Q91 97 59 112Z'],
  life:[152,134,
    'M62 111C52 88 11 111 6 43C22 51 61 43 63 87Q59 64 15 54C22 92 59 78 62 111ZM64 128C70 68 124 99 134 22Q80 39 68 80C68 11 123 24 146 6C145 124 82 64 64 128Z',
    'M31 66Q56 74 62 100Z',
    'M67 106Q76 61 119 42Q77 74 67 106Z'],
  motorcycle:[198,118,
    'M61 66A29 29 0 1 0 65 83L58 84A22 22 0 1 1 54 69ZM147 67A27 27 0 1 0 181 62L174 59Q163 54 155 59L167 85L165 64A20 20 0 1 1 151 71ZM14 20Q43 20 57 28Q58 40 78 40C88 41 86 12 129 27L139 21L144 24Q138 23 131 32C85 16 104 50 69 46Q54 45 48 33ZM123 6Q170 13 181 46Q174 37 157 33L170 46Q121 25 91 59Q111 33 156 32Q146 16 123 6ZM61 49L87 57L81 69Q77 57 61 49ZM28 85Q43 74 72 68L83 81Q70 75 28 85ZM66 98Q90 79 134 98Q102 91 66 98ZM122 85Q121 72 136 53L118 55Q139 40 161 50Q123 67 134 94Z',
    'M84 76Q103 54 136 53Q116 59 84 76Z',
    'M17 24L47 35L57 49Z'],
  pet:[145,124,
    'M22 75C2 69 0 29 24 41C45 53 45 82 22 75ZM23 72C13 68 6 39 24 48C38 56 39 78 23 72ZM54 49C32 48 30 0 55 7C75 12 73 50 54 49ZM54 46C43 45 39 10 56 14C69 18 68 47 54 46ZM88 50C66 47 78 0 98 10C116 18 105 51 88 50ZM89 47C76 45 86 11 99 17C110 23 101 48 89 47ZM111 75C90 71 115 27 134 42C147 53 128 79 111 75ZM112 72C98 68 122 37 133 50C139 58 124 75 112 72ZM48 113C22 116 21 93 37 81C48 73 50 54 73 54C92 54 94 71 107 79C128 93 122 129 80 113C113 120 113 95 98 84C90 78 86 63 73 63C60 63 55 78 45 85C33 95 32 114 48 113Z',
    'M18 65Q11 48 24 49Q17 52 18 65ZM45 35Q43 12 57 15Q49 17 45 35ZM82 34Q86 14 98 18Q88 19 82 34ZM109 62Q119 43 131 51Q120 49 109 62Z',
    'M44 117Q76 92 101 106Q102 115 86 111Q66 104 44 117Z'],
  business:[161,124,
    'M47 25Q47 6 65 6H93Q112 6 112 25H104Q104 14 93 14H65Q55 14 55 25ZM64 77Q6 71 6 51V41Q6 27 22 27H139Q155 27 155 41V51Q155 71 96 77V74Q147 64 147 50V43Q147 35 138 35H23Q14 35 14 43V50Q14 64 64 74ZM8 61L15 68L17 101Q17 110 26 110H135Q144 110 144 101L146 68L153 61V104Q153 118 139 118H22Q8 118 8 104ZM67 69Q67 65 71 65H89Q93 65 93 69V82Q93 86 89 86H71Q67 86 67 82ZM72 69V82H88V69Z',
    'M26 55Q12 43 33 41L82 39Q32 45 26 55Z',
    'M81 108Q135 99 142 74L138 97Q137 106 81 108Z']
}
function symbolSVG(key,foreground){
  const [w,h,main,cyan,red]=motifs[key]
  const light=foreground==='#000000'
  return '<svg viewBox="0 0 '+w+' '+h+'">'+
    '<path fill="'+(light?'black':'white')+'" fill-rule="evenodd" d="'+main+'"/>'+
    '<path fill="'+(light?'#005064':'#00E5FF')+'" d="'+cyan+'"/>'+
    '<path fill="'+(light?'#921A0D':'#FF3527')+'" d="'+red+'"/></svg>'
}
function illustration(box,type,assets,foreground){
  const key=Object.hasOwn(motifs,type)?type:'other'
  box.setAttribute('aria-hidden','true')
  const draw=()=>{box.innerHTML=symbolSVG(key,foreground)}
  if(foreground==='#000000') return draw()
  const png=assets?.[key]
  if(!/^data:image\/png;base64,[A-Za-z0-9+/]+=*$/.test(png)) return draw()
  const image=document.createElement('img')
  image.alt=''
  image.onerror=draw
  image.src=png
  box.append(image)
}
function policyDisplay({restricted,policyNumber:n,policyMode:mode='full'}){
  if(restricted || typeof n!=='string' || !n.trim()) return ''
  if(mode==='full') return n
  if(mode!=='masked') return ''
  const chars=Array.from(n)
  if(n.startsWith('•••') && chars.length<=6) return n
  return chars.length>3?'•••'+chars.slice(-3).join(''):''
}
// Creation only. Inputs come from the vetted public service list, never raw documents.
const services={
  line:['LINE','chat'], whatsapp:['WhatsApp','chat'], messenger:['Messenger','chat'],
  telegram:['Telegram','chat'], chat:['Web chat','chat'], contact:['Contact','book'],
  call:['Call assistance','phone'], claims:['Claims','document'],
  roadside:['Roadside','wrench'], towing:['Towing','truck'], garages:['Garages','tools'],
  hospitals:['Hospitals','hospital'], travel:['Travel help','headset'], repairs:['Repairs','tools'],
  vet:['Vet network','paw'], email:['Email','mail'], website:['Website','globe'],
  policy:['Policy details','card']
}
const helpByType={
  health:['hospitals'], group:['hospitals'], critical:['hospitals'], accident:['hospitals'],
  life:['policy'], savings:['policy'], car:['roadside','towing','garages'],
  compulsory:['policy'], motorbike:['roadside','towing','garages'], travel:['travel'],
  home:['repairs'], pet:['vet'], device:['repairs'], business:['policy'], other:['policy']
}
const channelPaths={
  line:['line.me',/^\/(?:R\/)?ti\/p\/(?:@|%40)[\w.-]+\/?$/i],
  whatsapp:['wa.me',/^\/[1-9]\d{6,14}\/?$/],
  messenger:['m.me',/^\/[a-z0-9][\w.]*\/?$/i],
  telegram:['t.me',/^\/[a-z][a-z0-9_]{4,31}\/?$/i]
}
function validTarget({kind,target},hosts){
  if(typeof target!=='string' || !target || /[\s\x00-\x1f\x7f]/.test(target)) return false
  if(kind==='call') return /^\+?\d{3,15}$/.test(target)
  if(kind==='email') return /^[\w.+-]+@[\w.-]+\.[a-z]{2,}$/i.test(target)
  // Conservative subset of direct public links. No query, fragment or nested URL.
  if(!/^https:\/\/[a-z0-9.-]+\.[a-z]{2,}(\/[\w./@%-]*)?$/i.test(target)) return false
  let url
  try { url=new URL(target) } catch { return false }
  const {hostname,pathname}=url
  if(hostname.split('.').some(label=>!label || /^-|-$|^xn--/.test(label))) return false
  if(target.slice(8).split('/').slice(1).some(part=>part==='.' || part==='..')) return false
  if(Object.hasOwn(channelPaths,kind)){
    const [host,pattern]=channelPaths[kind]
    return host===hostname && pattern.test(pathname) && !pathname.includes('..')
  }
  return Array.isArray(hosts) && hosts.includes(hostname) &&
    !Object.values(channelPaths).some(([host])=>hostname===host) &&
    !/[%@]|\/\/|(?:^|\/)\.{1,2}(?:\/|$)/.test(target.slice(8)) &&
    !/\/(?:login|redirect|oauth|send|share|track)(?:\/|$)/i.test(pathname)
}
function planActions(d){
  if(d.restricted || d.noContacts) return []
  const groups=new Map()
  for(const item of Array.isArray(d.candidates)?d.candidates:[]){
    if(!item || item.verified!==true || typeof item.kind!=='string' || !Object.hasOwn(services,item.kind) ||
       !['insurer','region','product'].every(k=>typeof d[k]==='string' && d[k].trim() && d[k]===item[k]) ||
       !validTarget(item,d.hosts)) continue
    const {kind,target}=item
    if(typeof d.policyNumber==='string' && d.policyNumber.length>=4 &&
       target.toLowerCase().includes(d.policyNumber.toLowerCase())) continue
    if(!groups.has(kind)) groups.set(kind,new Map())
    const key=kind==='call'?target:kind==='email'?target.toLowerCase():
      new URL(target).href.replace(/\/$/,'')
    groups.get(kind).set(key,target)
  }
  // Source order reflects official product/region preference after verification.
  const available=k=>groups.get(k)?.size===1 && !d.exclude?.includes(k)
  const channels=[...groups.keys()].filter(k=>services[k][1]==='chat' && available(k))
  const prefer=d.prefer ?? (d.first==='contact' || services[d.first]?.[1]==='chat'?d.first:undefined)
  const primary=prefer===undefined?channels[0]:channels.find(k=>k===prefer)
  const help=Object.hasOwn(helpByType,d.type)?helpByType[d.type]:helpByType.other
  const selectedHelp=help.includes(d.first)?[d.first,...help]:help
  const order=[primary||'contact','call','claims',...selectedHelp,'email','website','policy']
  const seen=new Set(), actions=[]
  let helped=false
  for(const kind of new Set(order)){
    if(!available(kind) || (help.includes(kind) && helped)) continue
    const [[key,target]]=groups.get(kind)
    if(seen.has(key)) continue
    seen.add(key)
    if(help.includes(kind)) helped=true
    actions.push({kind,target})
  }
  const index=actions.findIndex(a=>a.kind===d.first)
  if(index>0) actions.unshift(...actions.splice(index,1))
  return actions
}
// 24-unit transparent line artwork. Geometry is constant, never provider input.
const strokes={
  chat:'M5 17a9 8 0 1 1 4 2L3 22z M8 11h.1 M12 11h.1 M16 11h.1',
  phone:'M4 3h4l2 5-3 2q2 5 7 7l2-3 5 2v4q0 2-4 1Q5 18 3 7q-1-4 1-4z',
  document:'M5 2h9l5 5v15H5z M14 2v6h5 M9 12h6 M9 16h5',
  wrench:'M14 4a6 6 0 0 1 4-1l-4 4 3 3 4-4a6 6 0 0 1-8 7l-8 8-2-2 8-8q-1-4 3-7z',
  truck:'M2 17v-4h12V6h5l3 6v5h-2 M14 12h8 M8 17h8 M3 13l7-9h2v9 M4 12v-3 M4 17a2 2 0 1 0 4 0a2 2 0 1 0-4 0 M16 17a2 2 0 1 0 4 0a2 2 0 1 0-4 0',
  hospital:'M6 21V3h12v18 M6 9H2v12h20V9h-4 M10 21v-6h4v6 M12 6v5 M9.5 8.5h5',
  headset:'M3 14v-2a9 9 0 0 1 18 0v5q0 4-5 4h-4 M3 12h4v6H4l-1-1z M21 12h-4v6h3',
  tools:'M4 3l4 2v2l13 13-1 1L7 8H5z M14 8l5-5 2 2-5 5 M9 13l-6 6 2 2 6-6',
  paw:'M5 18q0-3 5-7 2-2 4 0 5 4 5 7 0 4-7 2-7 2-7-2z M3 8v2 M8 4v2 M16 4v2 M21 8v2',
  mail:'M2 5h20v14H2z M2 6l10 8L22 6',
  globe:'M2 12a10 10 0 1 0 20 0a10 10 0 1 0-20 0 M2 12h20 M12 2q-9 10 0 20 9-10 0-20z',
  card:'M2 5h20v14H2z M6 10a2 2 0 1 0 4 0a2 2 0 1 0-4 0 M5 16q3-5 6 0 M14 10h5 M14 14h4',
  book:'M5 3h15v18H5z M3 7h3 M3 12h3 M3 17h3 M11 9a2 2 0 1 0 4 0a2 2 0 1 0-4 0 M9 16q4-6 8 0'
}
function renderAction(parent,{kind,target},activate,cap){
  const [label,icon]=services[kind]
  const method=kind==='call'?'dial':kind==='email'?'compose':'https'
  const live=typeof activate==='function' && cap?.[method]===true
  const el=document.createElement(live?'button':'div')
  el.className='action '+kind
  if(live){
    el.type='button'
    el.onclick=event=>{if(event.isTrusted) activate(kind,target)}
    if(cap.icons!==false){
      el.innerHTML='<svg aria-hidden="true" viewBox="0 0 24 24" fill="none" stroke="currentColor" '+
        'stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="'+strokes[icon]+'"/></svg>'
    }
  }
  const text=document.createElement('span')
  text.textContent=live?label:label+' · '+target
  el.append(text)
  parent.append(el)
}
// Populate the private expanded page when supported, including overflow.
function details(root,d,activate){
  root.replaceChildren()
  root.removeAttribute('style')
  root.className=''
  if(d.restricted) return
  root.className='ic'
  for(const [key,value] of Object.entries(d.theme)) root.style.setProperty('--'+key,value)
  for(const item of planActions(d)) renderAction(root,item,activate,d.cap)
}
function paint(root,d,now,activate,assets){
  const [event,date]=status(d,now)
  const add=(parent,tag,cls='',text='')=>{
    const el=document.createElement(tag)
    el.className=cls
    el.textContent=text
    parent.append(el)
    return el
  }
  function start(mode,theme){
    root.replaceChildren()
    root.className='ic '+mode
    root.removeAttribute('style')
    for(const [key,value] of Object.entries(theme)) root.style.setProperty('--'+key,value)
  }
  const fits=()=>root.scrollHeight<=root.clientHeight && root.scrollWidth<=root.clientWidth &&
    [...root.querySelectorAll('button,button span')].every(el=>el.scrollWidth<=el.clientWidth)
  if(d.restricted){
    start('neutral',{field:'#173247',onField:'#FFFFFF'})
    add(root,'b','','Reminder')
    add(root,'div','event',event)
    if(fits()) return true
    root.replaceChildren()
    return false
  }
  // Route legacy policy facts through the same privacy and fit rules exactly once.
  const labels=new Set(['Policy','Policy number',d.policyLabel||'Policy'])
  const old=(d.facts||[]).filter(([key])=>labels.has(key))
  const facts=(d.facts||[]).filter(([key])=>!labels.has(key))
  const number=policyDisplay(!Object.hasOwn(d,'policyNumber') && old.length===1
    ? {...d,policyNumber:old[0][1]} : d)
  const policy=number?[d.policyLabel||'Policy',number]:null
  if(policy) facts.unshift(policy)
  const actions=planActions(d)
  const missingChat=!d.noContacts && !actions.some(a=>a.kind==='contact' || services[a.kind][1]==='chat')
  const call=actions.find(a=>a.kind==='call')
  const height=root.clientHeight
  // Large cards always show the digits. Compact cards need them when Call is absent.
  const dial=call && typeof activate==='function' && d.cap?.dial===true
  const buttons=actions.filter(a=>a!==call || dial)
  const modes=height>=560?['tall','','tight']:height>=330?['','tight']:['tight']
  const limit=height>=560?6:height>=330?4:height>=220?2:1
  const min=buttons.length?1:0
  for(let n=Math.min(limit,buttons.length);n>=min;n--){
    for(const mode of modes){
      for(const count of [4,2,0]){
        start(mode,d.theme)
        const hero=add(root,'header'), title=add(hero,'div')
        if(d.provider) add(title,'div','name',d.provider)
        add(title,'div','title',d.label)
        add(title,'div','event',event)
        if(date) add(title,'div','date',date)
        if(call && (height>=330 || !buttons.slice(0,n).includes(call)))
          add(title,'div','assistance','Call · '+call.target)
        if(d.motif) illustration(add(hero,'div','art'),d.motif,assets,d.theme.onField)
        function fact(parent,pair){
          const [key,value]=pair
          const cell=add(parent,'div',pair===policy?'policy':'')
          add(cell,'small','',key)
          add(cell,'b','',value)
        }
        if(count && facts.length){
          const grid=add(root,'section','facts')
          facts.slice(0,count).forEach(pair=>fact(grid,pair))
        }
        if(!count && policy && n!==1) fact(root,policy)
        if(n){
          const bar=add(root,'footer',n===1?'single':'')
          if(!count && policy && n===1) fact(bar,policy)
          for(const item of buttons.slice(0,n)) renderAction(bar,item,activate,d.cap)
          for(const label of bar.querySelectorAll('button span')){
            if(label.scrollWidth>label.clientWidth) label.previousElementSibling?.remove()
          }
        }
        if(missingChat){
          add(root,'small','unavailable',actions.length?'Messaging unavailable':'Contact unavailable')
        }
        if(fits()) return true
        if(!count && mode==='tight'){
          root.querySelector('.name')?.remove()
          if(fits()) return true
          if(actions.length && missingChat){
            // Keep assistance accessible. Report missing messaging in handover if too tight.
            root.querySelector('.unavailable')?.remove()
            if(fits()) return true
          }
          if(n===min){
            root.querySelector('.art')?.remove()
            if(fits()) return true
          }
        }
      }
    }
  }
  root.replaceChildren()
  return false
}
</script>
```

## Reject and regenerate before delivery

- Compare the generated result against the filled request in each offered size, after resizing back, after a date change and with larger type. Check the **actual** card or preview if accessible. Otherwise report checks as design-only and ask for on-device inspection. Never claim device fidelity from this reference.
- Reject any missing, clipped or altered approved policy display, privacy mismatch, generic purple panels, missing approved theme without system override, a boxed or haloed silhouette, filled openings, missing motif without fallback, giant number, slider, internal scrolling, cut-off amounts/dates, empty shells, unlabeled icons, inaccessible contrast a misleading or displaced primary action, an unsupported control, a missing label or mismatched icon. Rebuild in the original chat from the approved recipe and template, preserving data and permissions. Review changed private fields or visibility once and respect scoped permissions. If unsupported, disclose exactly what was reduced and request a larger size or offer the static fallback.
- Recheck restricted output, local day transitions, text contrast, tint, supported links and hit areas (target 48 logical units on Android, 44 on Apple). No network during resize or refresh. Never bypass a host limit or promise a refresh time.
