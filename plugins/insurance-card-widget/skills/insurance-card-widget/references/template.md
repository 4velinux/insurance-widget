# Widget build sheet · 0.3.0

## Handoff to Claude's mobile widget capability

Read this whole file. Pass a filled version of this instruction **and the relevant layout, resolved colors, drawing and logic below** into the actual widget creation or edit request. Don't hand off a generic summary or rely on the builder seeing these files. These are reference primitives, not a documented Claude API. Translate to the supported widget format. Never substitute a web page or standalone HTML artifact for a widget.

> Make or rebuild one Claude Home Screen widget for [device, allowed sizes, privacy]. Bind only [approved literal values, calculation dates, allowed actions]. Use [resolved six hex tokens and original type motif]. Recompute [event rule] on local refresh. On every resize recompose the following fixed, non-scrolling layouts from the same data. Keep the exact event date beside a compact countdown. Reserve space for claims before secondary rows. Preserve hierarchy on monochrome surfaces. Use only the supported controls listed here. No network or permissions for data, feeds or assets. Return the widget card and report any missing features.

Bind fields explicitly. Omit unknowns. Use local ISO calendar dates for due (unpaid only) and end (last covered day). Translate strings and date formatting for the user's locale. Supply label (approved type or short title), optional provider, motif, theme, facts as ordered [label,value] pairs (masked Policy, Paid including currency, Cover through if distinct, interval or extra), contacts as [purpose/channel,value] pairs, claims and secondary as approved descriptive labels. Use an ordered list without gaps. Include a masked suffix only after applying step 2, never pass an unmasked ID into this reference. Refresh dependent facts with the event. Order claims text first and set claimsTextFirst=true if a claims channel is available without a claims button. For example, consider network garages for motor, network hospitals for health or repair services for home. Service shortcuts require the same explicit lookup permission, destination checks and approval as contacts. Pass only supported action labels matched to a verified, approved destination or confirmed local action handler. Keep URLs out of text interpolation. Use host action bindings, never generate executable strings. Restricted inputs contain only restricted=true and approved calculation dates. Neutralize before constructing any view.

| Usable example at default font | Private composition, top to bottom |
|---|---|
| 380 × 175 small wide | Illustrated title, event and date. Masked policy beside claims, or claims text. |
| 380 × 270 medium | Same hero, 2 × 2 facts, claims. |
| 380 × 364 square | Add labeled contact rows and a policy-specific action where they fit. |
| 380 × 645 tall | Enlarge art and spacing, show complete approved grid, labeled channels, full-width claims and secondary action. |

These are fitting examples, never assumed platform sizes. Apply the most detailed variant that fits both dimensions. Reduce space, secondary actions, extra contacts and optional facts before removing the motif. Keep the event and date together. Never clip, auto-shrink type, scroll or hide core facts behind tabs. If even the minimal layout fails, request a larger size or provide the text fallback. No empty cards or placeholders. Where custom drawing isn't supported use a built-in type symbol or a plain type title. If colors are overridden, preserve event wording, weight, spacing, separators and labels using system foreground/background pairs.

## Reusable rendering reference

This self-contained reference is also the offline layout test. Adapt primitives rather than assuming DOM, SVG, JavaScript, custom fonts or tap targets exist. The host calls paint on creation, refresh and size/text changes. Mount into an empty root sized by its parent or stylesheet, with no inline styling. Bind activate to the host's allowed operations only. A false result requires a larger size or fallback.

```html
<style>
.ic,.ic *{box-sizing:border-box}
.ic{font:1rem/1.2 Arial,sans-serif;border-radius:24px;padding:14px;
  display:flex;flex-direction:column;gap:10px;background:var(--field);color:var(--onField);
  overflow-wrap:anywhere;font-variant-numeric:tabular-nums}
.ic header,.ic footer,.ic .row{display:flex;align-items:center;justify-content:space-between;gap:8px}
.ic header{flex:1}
.ic .name{font-size:.91em;font-weight:600}
.ic .title{font-size:1.25em;font-weight:750}
.ic .event{font-weight:750;font-size:1.42em;letter-spacing:-.025em;margin:3px 0}
.ic .art{width:32%;flex:none}
.ic svg{display:block;width:100%}
.ic section{background:var(--surface);color:var(--ink);padding:10px 14px;border-radius:16px}
.ic .facts{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:8px 14px}
.ic small{font-size:.84em;display:block}
.ic .row{padding:6px 0}
.ic .row+.row{border-top:1px solid currentColor}
.ic button{font:inherit;font-weight:750;border:none;border-radius:24px;min-height:48px;
  padding:6px 15px;background:var(--accent);color:var(--onAccent);flex:1}
.ic .second{background:var(--surface);color:var(--ink)}
.ic.tight{padding:10px 14px;gap:6px}
.ic.tight .event{font-size:1.2em;margin:0}
.ic.tight .art{width:26%}
.ic.tight section{padding:7px 12px}
.ic.tight .facts{row-gap:4px}
.ic.tall{padding:20px;gap:14px}
.ic.tall .art{width:35%}
.ic.tall .event{font-size:1.55em}
.ic.tall .row{padding:10px 0}
.ic.tall footer{flex-direction:column;align-items:stretch}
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
          surface:white,ink:foreground(field)===white?field:black}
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
// Constant vector paths only. Never put user or website strings into markup.
function illustration(type){
  const art={
    motor:'<path fill="#d6ecff" d="M7 57Q7 49 15 47L33 43 50 23H86L101 43Q114 44 114 54V69H7Z"/><path fill="#28629a" d="M42 43 55 28H66V43ZM71 28H84L94 43H71Z"/><path stroke="var(--accent)" stroke-width="5" d="M8 54h14m80 0h12"/><g fill="#e2f3ff" stroke="#122e4c" stroke-width="7"><circle cx="30" cy="68" r="9"/><circle cx="92" cy="68" r="9"/></g>',
    home:'<path fill="#e5f5ff" d="M25 42 60 13 95 42V76H25Z"/><path stroke="#4992ba" stroke-width="8" fill="none" d="M14 48 60 10 106 48"/><path fill="#255575" d="M51 76V50H69V76"/>',
    health:'<path fill="#ffe5ee" d="M60 78Q-6 36 26 17Q45 7 60 29Q75 7 94 17Q126 36 60 78"/><path stroke="#873558" fill="none" stroke-width="5" d="M25 44H46L52 34 61 57 68 44H92"/>',
    travel:'<circle cx="56" cy="47" r="33" fill="#94d5f5"/><path fill="white" d="M9 33 112 9 65 73 52 47 91 22 46 42Z"/>',
    other:'<path fill="#e5f5ff" d="M60 8 95 21Q95 66 60 80Q25 66 25 21Z"/><path stroke="#22516c" fill="none" stroke-width="7" d="M42 43 55 56 79 31"/>'
  }
  return '<svg aria-hidden="true" viewBox="0 0 120 88"><path fill="#ffffff" opacity=".13" d="M0 55 110 0H120V19L0 79Z"/><circle cx="88" cy="26" r="24" fill="var(--accent)"/><ellipse cx="60" cy="79" rx="52" ry="6" opacity=".22"/>'+
    (Object.hasOwn(art,type)?art[type]:art.other)+'</svg>'
}
function paint(root,d,now,activate){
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
  const fits=()=>root.scrollHeight<=root.clientHeight && root.scrollWidth<=root.clientWidth
  if(d.restricted){
    start('neutral',{field:'#173247',onField:'#FFFFFF'})
    add(root,'b','','Reminder')
    add(root,'div','event',event)
    if(fits()) return true
    root.replaceChildren()
    return false
  }
  const facts=d.facts||[], contacts=d.contacts||[]
  const height=root.clientHeight
  // Try richer variants first. Protect a text-only claims channel when applicable.
  const minRows=!d.claims && d.claimsTextFirst && contacts.length?1:0
  for(const mode of height>=560?['tall','','tight']:height>=330?['','tight']:['tight']){
    for(const count of [4,2,0]){
      for(let rows=Math.min(4,contacts.length);rows>=minRows;rows--){
        for(const second of d.secondary&&count?[true,false]:[false]){
          start(mode,d.theme)
          const hero=add(root,'header'), title=add(hero,'div')
          if(d.provider) add(title,'div','name',d.provider)
          add(title,'div','title',d.label)
          add(title,'div','event',event)
          if(date) add(title,'div','date',date)
          if(d.motif) add(hero,'div','art').innerHTML=illustration(d.motif)
          function fact(parent,[key,value]){
            const cell=add(parent,'div')
            add(cell,'small','',key)
            add(cell,'b','',value)
          }
          if(count && facts.length){
            const grid=add(root,'section','facts')
            facts.slice(0,count).forEach(pair=>fact(grid,pair))
          }
          if(rows){
            const list=add(root,'section')
            for(const [key,value] of contacts.slice(0,rows)){
              const line=add(list,'div','row')
              add(line,'small','',key)
              add(line,'b','',value)
            }
          }
          if(d.claims||second){
            const bar=add(root,'footer')
            if(!count && facts.length && !rows) fact(bar,facts[0])
            for(const key of ['claims','secondary']){
              if(!d[key] || (key==='secondary'&&!second)) continue
              const button=add(bar,'button',key==='secondary'?'second':'',d[key])
              button.onclick=()=>activate(key)
            }
          }
          if(fits()) return true
          if(!count && rows===minRows && mode==='tight'){
            // Keep claims and date even when the last optional fact is too long.
            root.querySelector('footer div')?.remove()
            if(fits()) return true
            root.querySelector('.name')?.remove()
            if(fits()) return true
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
- Reject generic purple panels, missing approved theme without system override, missing motif without fallback, giant number, slider, internal scrolling, cut-off amounts/dates, empty shells, unlabeled icons, inaccessible contrast or a displaced approved claims action. Rebuild in the original chat from the approved recipe and template, preserving data and permissions. Re-run both approvals for edits or changes to displayed fields, destinations, colors or privacy. If unsupported, disclose exactly what was reduced and request a larger size or offer the static fallback.
- Recheck restricted output, local day transitions, text contrast, tint, supported links and hit areas (target 48 logical units on Android, 44 on Apple). No network during resize or refresh. Never bypass a host limit or promise a refresh time.
