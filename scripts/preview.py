"""Offline synthetic regression and preview of the actual uploaded reference."""
import argparse
from base64 import b64encode
import re
from pathlib import Path
from shutil import which
from zipfile import ZipFile

from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parents[1]
SIZES = dict(wide=175, medium=270, square=364, tall=645)
DATA = dict(provider="Demo Mutual", label="Car insurance", motif="motor",
            due="2027-01-10", end="2027-09-30",
            policyNumber="DEMO-118",
            facts=[["Paid", "THB 6,200"],
                   ["Cover through", "30 Sep 2027"], ["Billing", "Quarterly"]],
            type="car", insurer="Demo Mutual", region="TH", product="Demo",
            hosts=["example.org"], cap=dict(https=True, dial=True, compose=True))
# Synthetic records stand in for the reviewed service list. No real accounts or navigation.
DATA["candidates"] = [dict(kind=kind, target=target, verified=True,
                           insurer="Demo Mutual", region="TH", product="Demo")
                      for kind, target in [
                          ("chat", "https://example.org/chat"), ("call", "+12025550149"),
                          ("email", "help@example.org"),
                          *((k, "https://example.org/" + k) for k in
                            "claims roadside towing garages hospitals travel repairs vet website policy".split())]]
LONG = "00-DEMO/aB.09-EXAMPLE0000123456789XYZ"
TYPES = {"Car": "motor", "Health": "health", "Travel": "travel",
         "Home and contents": "home", "Personal accident": "other", "Life": "life",
         "Motorbike": "motorcycle", "Pet": "pet", "Business": "business",
         "Group health": "health", "Critical illness": "health", "Compulsory motor": "motor",
         "Device": "other", "Savings or annuity": "life", "Other": "other"}


TYPE_KEYS = dict(zip(TYPES, "car health travel home accident life motorbike pet business "
                      "group critical compulsory device savings other".split()))


def check_fields(page, grid, output):
    """Sample real rendered pixels, including a known opening in each design."""
    page.evaluate("""async types=>{
      const grid=document.querySelector('article')
      grid.replaceChildren()
      grid.style.gridAutoRows='175px'
      for(const [label,motif] of Object.entries(types).slice(0,9)){
        for(const [field,accent,raster] of [
          ['#003B71','#FF5011',true],['#87164A','#FFE173',false],['#FFDB84','#003B71',true]
        ]){
          const card=document.createElement('main')
          grid.append(card)
          const d={...data,label,motif,theme:resolveTheme(field,accent)}
          if(!paint(card,d,new Date(2026,11,17),()=>{},raster?assets:null))
            throw Error(label+' failed to fit on '+field)
          const art=card.querySelector('.art')
          art.dataset.motif=motif
          if(d.theme.onField==='#000000' || !raster){
            if(art.querySelector('path').getAttribute('fill')!==
                (d.theme.onField==='#000000'?'black':'white')) throw Error(label+' wrong foreground')
          }else await art.querySelector('img').decode()
        }
      }
    }""", TYPES)
    shot = grid.screenshot(path=output / "gallery-fields.png", scale="css")
    page.evaluate(r"""async png=>{
      const image=new Image()
      image.src='data:image/png;base64,'+png
      await image.decode()
      const canvas=document.createElement('canvas')
      canvas.width=image.width
      canvas.height=image.height
      const ctx=canvas.getContext('2d')
      ctx.drawImage(image,0,0)
      const holes={motor:[45,52],health:[42,48],travel:[123,49],home:[76,82],
        other:[54,42],life:[95,51],motorcycle:[36,92],pet:[73,88],business:[80,75]}
      for(const art of document.querySelectorAll('.art')){
        const key=art.dataset.motif
        const [w,h]=motifs[key], [x,y]=holes[key]
        const box=art.getBoundingClientRect()
        const scale=Math.min(box.width/w,box.height/h)
        const field=getComputedStyle(art.closest('main')).backgroundColor.match(/\d+/g).map(Number)
        for(const [u,v] of [[x,y],[2,2],[w-2,h-2]]){
          const px=Math.floor(box.left+box.width/2+(u-w/2)*scale)
          const py=Math.floor(box.top+box.height/2+(v-h/2)*scale)
          const rgba=ctx.getImageData(px,py,1,1).data
          if(field.some((c,i)=>rgba[i]!==c)) throw Error(key+' field obscured at '+[u,v]+': '+rgba)
        }
      }
    }""", b64encode(shot).decode())
    print("9 symbols × 3 fields passed rendered pixel checks")


def gallery(page, palettes, review, output):
    """Check both art paths for every type. One card per fixed-size grid cell."""
    page.set_viewport_size(dict(width=1188, height=900))
    page.evaluate("""markup=>document.querySelector('main').outerHTML=markup""", """<style>
      body{margin:0;background:#F0F5FF}
      article{padding:12px;display:grid;grid-template-columns:repeat(3,380px);gap:12px}
      article main{height:100%;width:100%;min-height:0}
    </style><article></article>""")
    grid = page.locator("article")
    for name, height in SIZES.items():
        for raster in (True, False):
            page.evaluate("""async ({types,keys,height,palettes,raster})=>{
              const grid=document.querySelector('article')
              grid.replaceChildren()
              grid.style.gridAutoRows=height+'px'
              for(const [label,motif] of Object.entries(types)){
                const card=document.createElement('main')
                grid.append(card)
                const d={...data,label,motif,theme:resolveTheme(...palettes[motif]),
                  policyNumber:'DEMO-'+(100+grid.childElementCount),type:keys[label]}
                if(!paint(card,d,new Date(2026,11,17),()=>{},raster?assets:null))
                  throw Error(label+' failed to fit')
                const art=card.querySelector(raster?'.art img':'.art svg')
                if(raster) {
                  await art.decode()
                  if(art.src!==assets[motif]) throw Error(label+' wrong sprite')
                  const c=document.createElement('canvas')
                  const w=c.width=art.naturalWidth, h=c.height=art.naturalHeight
                  const ctx=c.getContext('2d')
                  ctx.drawImage(art,0,0)
                  const rgba=ctx.getImageData(0,0,w,h).data
                  let solid=0, feather=0
                  for(let y=0;y<h;y++) for(let x=0;x<w;x++){
                    const alpha=rgba[4*(y*w+x)+3]
                    if(alpha && Math.min(x,y,w-x-1,h-y-1)<10)
                      throw Error(label+' sprite edge')
                    if(alpha===255) solid++
                    else if(alpha) feather++
                    // At least one channel stays bright even on antialiased edges.
                    const i=4*(y*w+x)
                    if(alpha && Math.max(rgba[i],rgba[i+1],rgba[i+2])<245)
                      throw Error(label+' matte at '+[x,y])
                  }
                  if(!feather || solid<w*h*.05 || solid>w*h*.5) throw Error(label+' sparse silhouette')
                }
                if(!art || art.clientWidth<80 || art.clientHeight<60 ||
                   card.querySelector('.title').textContent!==label ||
                   card.querySelector('.policy b').textContent!==d.policyNumber ||
                   !card.innerText.includes('10 Jan 2027') || card.querySelector('button')?.textContent!=='Web chat' ||
                   (!card.querySelector('.call') && !card.innerText.includes('+12025550149')) ||
                   [...card.querySelectorAll('button')].some(b=>!b.querySelector('svg[aria-hidden=true]') ||
                      !b.innerText || b.clientHeight<48 || b.clientWidth<48 || b.scrollWidth>b.clientWidth) ||
                   (height>=364 && !card.querySelector('.'+helpByType[d.type][0])))
                  throw Error(label+' missing content')
                for(const node of [art,art.parentElement]){
                  const style=getComputedStyle(node)
                  if(style.backgroundColor!=='rgba(0, 0, 0, 0)' || style.backgroundImage!=='none' ||
                     style.boxShadow!=='none' || style.filter!=='none') throw Error(label+' art backing')
                }
                if(!raster) {
                  const b=art.getBBox(), v=art.viewBox.baseVal
                  if(b.x<3 || b.y<3 || b.x+b.width>v.width-3 || b.y+b.height>v.height-3)
                    throw Error(label+' clipped path')
                }
              }
            }""", dict(types=TYPES, keys=TYPE_KEYS, height=height, palettes=palettes, raster=raster))
            if raster or name == "wide":
                file = name if raster else 'paths'
                grid.screenshot(path=output / f"gallery-{file}.png", scale="css")
                if review and file == 'wide':
                    page.screenshot(path=review / 'nine-symbols.png',
                                    clip=dict(x=0, y=0, width=1188, height=573))
    check_fields(page, grid, output)
    print('15 types × 4 sizes × PNG and vector passed')


def check_policy(page, root, review, output):
    # Actual line rectangles catch clipping that scrollHeight rounding can miss.
    page.evaluate("""() => {
      window.visiblePolicy = (options, expected) => {
        const box=document.querySelector('main')
        if (!render({...data,...options})) return false
        const values=box.querySelectorAll('.policy b')
        if (values.length!==1 || values[0].textContent!==expected) return false
        const range=document.createRange()
        range.selectNodeContents(values[0])
        const bounds=box.getBoundingClientRect()
        const lines=[...range.getClientRects()]
        return lines.length>0 && lines.every(r=>r.width>0 && r.height>0 &&
          r.left>=bounds.left && r.right<=bounds.right &&
          r.top>=bounds.top && r.bottom<=bounds.bottom)
      }
    }""")
    for name, height in [*SIZES.items(), ("wide", 175)]:
        page.set_viewport_size(dict(width=380, height=height))
        for label, motif in TYPES.items():
            options = dict(label=label, motif=motif, policyNumber=LONG)
            assert page.evaluate("d=>visiblePolicy(d,d.policyNumber)", options), (name, label)
            assert "10 Jan 2027" in root.inner_text() and "Web chat" in root.inner_text()
            if review and label == "Home and contents":
                page.screenshot(path=review / f"long-{name}.png", omit_background=True)
        for options in [dict(candidates=[], facts=[]),
                        dict(candidates=DATA["candidates"][1:2], cap={}), {}]:
            options["policyNumber"] = LONG
            assert page.evaluate("d=>visiblePolicy(d,d.policyNumber)", options), (name, options)
            if "cap" in options:
                assert "+12025550149" in root.inner_text()
        if name == "wide":
            page.screenshot(path=output / "sim-long.png", omit_background=True)
        assert page.evaluate("""() => {
          const {policyNumber, ...old} = data
          old.facts = [['Paid','THB 500'],['Policy','•••118']]
          return render(old) && document.querySelector('.policy b').textContent === '•••118'
        }""")
        assert page.evaluate("""visiblePolicy({facts:[['Policy','DEMO-OLD']],
                                policyMode:'masked'},'•••118')""")
        assert "DEMO-OLD" not in root.inner_html()
        assert page.evaluate("visiblePolicy({policyMode:'masked'},'•••118')")
        assert DATA["policyNumber"] not in root.inner_html()
        assert page.evaluate("visiblePolicy({policyNumber:'•••118',policyMode:'masked'},'•••118')")
        for override in [dict(policyMode="omit"), dict(policyNumber=None), dict(policyNumber=" ")]:
            assert page.evaluate("d=>render({...data,...d})", override)
            assert not root.locator(".policy").count() and DATA["policyNumber"] not in root.inner_html()
        assert page.evaluate("visiblePolicy({policyNumber:'00  DEMO/<b>'},'00  DEMO/<b>')")
        assert not root.locator(".policy b b").count()
    # Representative private Apple medium, large and extra-large bounds, then restricted small.
    for width, height in [(338, 158), (338, 354), (720, 354)]:
        page.set_viewport_size(dict(width=width, height=height))
        assert page.evaluate("n=>visiblePolicy({policyNumber:n},n)", LONG), (width, height)
        if review:
            page.screenshot(path=review / f"apple-{width}-{height}.png", omit_background=True)
    page.set_viewport_size(dict(width=158, height=158))
    assert page.evaluate("render({...data,restricted:true})")
    assert root.inner_text().splitlines() == ["Reminder", "24 days"]
    assert DATA["policyNumber"] not in root.inner_html()
    if review:
        page.screenshot(path=review / "apple-small.png", omit_background=True)
    page.set_viewport_size(dict(width=380, height=175))
    assert not page.evaluate("render({...data,policyNumber:'DEMO'.repeat(150)})")
    assert root.inner_html() == ""


def check_actions(page, root, output):
    # All handlers are local spies. Provider-shaped fixtures never leave this offline page.
    page.evaluate("""() => {
      const extra={line:'https://line.me/R/ti/p/%40example', whatsapp:'https://wa.me/12025550149',
        messenger:'https://m.me/example', telegram:'https://t.me/example',
        contact:'https://example.org/contact'}
      window.records=[...Object.entries(extra).map(([kind,target])=>
        ({...data.candidates[0],kind,target})),...data.candidates]
      window.action=null
    }""")
    for width, height in [(380, h) for h in SIZES.values()] + [(338, 158), (338, 354), (720, 354)]:
        page.set_viewport_size(dict(width=width, height=height))
        page.evaluate("""({keys,types})=>{
          const root=document.querySelector('main')
          for(const [label,type] of Object.entries(keys)){
            for(const prefer of ['line','whatsapp','messenger','telegram','chat','missing']){
              const d={...data,label,type,motif:types[label],candidates:records,prefer}
              const expected=prefer==='missing'?'contact':prefer
              if(!render(d) || root.querySelector('button')?.textContent!==services[expected][0] ||
                 !root.querySelector('button svg') || !root.innerText.includes(data.policyNumber) ||
                 !(root.querySelector('.assistance') || root.querySelector('.call')))
                throw Error(label+' '+prefer+' '+innerWidth+'x'+innerHeight)
              if(!render({...d,cap:{...data.cap,icons:false}}) || root.querySelector('button svg') ||
                 root.querySelector('button')?.textContent!==services[expected][0])
                throw Error('Missing text alternative')
            }
          }
        }""", dict(keys=TYPE_KEYS, types=TYPES))
    # A bound dialer must not hide the approved number on large private cards.
    phone = DATA["candidates"][1]["target"]
    for width, height in [(380, 364), (380, 645), (338, 354), (720, 354)]:
        page.set_viewport_size(dict(width=width, height=height))
        assert page.evaluate("n=>visiblePolicy({policyNumber:n},n)", LONG)
        assert root.inner_text().count(phone) == 1, (width, height, root.inner_text())
        assert root.get_by_role("button").first.inner_text() == "Web chat"
        root.get_by_role("button", name="Call assistance", exact=True).click()
        assert page.evaluate("action") == ["call", phone]
        assert page.evaluate("render({...data,policyMode:'omit'})")
        assert DATA["policyNumber"] not in root.inner_html() and phone in root.inner_text()
        for override in [dict(exclude=["call"]), dict(noContacts=True),
                         dict(candidates=[dict(DATA["candidates"][1], verified=False)])]:
            assert page.evaluate("d=>visiblePolicy(d,data.policyNumber)", override)
            assert phone not in root.inner_html() and not root.locator(".call").count()
    page.evaluate("window.action=null")
    page.set_viewport_size(dict(width=380, height=364))
    assert page.evaluate("""render({...data,candidates:records})""")
    assert root.get_by_role("button", name="LINE", exact=True).count() == 1
    page.evaluate("document.querySelector('button').click()")
    assert page.evaluate("action===null")
    page.screenshot(path=output / "line.png", omit_background=True)
    root.get_by_role("button", name="LINE", exact=True).click()
    assert page.evaluate("action") == ["line", "https://line.me/R/ti/p/%40example"]
    for name, opts in [
            ("whatsapp", "{type:'health',motif:'health',label:'Health',prefer:'whatsapp'}"),
            ("contact", "{type:'travel',motif:'travel',label:'Travel',prefer:'missing'}"),
            ("text-only", "{cap:{}}"),
            ("no-icons", "{cap:{...data.cap,icons:false}}"),
            ("unavailable", "{candidates:[]}"),
    ]:
        assert page.evaluate("render({...data,candidates:records,..." + opts + "})")
        if name in ("text-only", "unavailable"):
            assert not root.locator("button,a").count()
            assert ("Contact unavailable" if name == "unavailable" else "LINE ·") in root.inner_text()
        page.screenshot(path=output / (name + ".png"), omit_background=True)
    page.set_viewport_size(dict(width=420, height=540))
    page.evaluate("""() => {
      const root=document.querySelector('main')
      details(root,data,()=>{})
      if(!root.querySelector('.policy') || !root.querySelector('.email') ||
          !root.querySelector('.website')) throw Error('Missing overflow')
      details(root,{...data,restricted:true},()=>{})
      if(root.children.length || root.getAttribute('style')) throw Error('Restricted details')
      details(root,data,null)
      if(root.querySelector('button')) throw Error('Missing handler')
      root.replaceChildren()
      const grid=document.createElement('footer')
      root.append(grid)
      for(const item of records){
        renderAction(grid,item,(key,target)=>window.action=[key,target],data.cap)
        const el=grid.lastChild
        const svg=el.querySelector('svg')
        const b=svg.getBBox()
        if(b.x<1 || b.y<1 || b.x+b.width>23 || b.y+b.height>23 ||
           !el.textContent || el.scrollWidth>el.clientWidth ||
           svg.querySelector('path').getAttribute('d')!==strokes[services[item.kind][1]])
          throw Error('Bad icon '+item.kind)
      }
    }""")
    page.screenshot(path=output / "action-icons.png", omit_background=True)
    for item in page.evaluate("records"):
        button = root.locator("button." + item["kind"])
        button.click()
        assert page.evaluate("action") == [item["kind"], item["target"]]
    print("15 types × 7 bounds × 6 channel outcomes with and without icons passed")


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--review", type=Path, help="Extra category, long-number and Apple size simulations")
    args = parser.parse_args()
    output = args.review or ROOT / "docs/images"
    output.mkdir(exist_ok=True, parents=True)
    with ZipFile(ROOT / "dist/insurance-card-widget.zip") as package:
        template = package.read("insurance-card-widget/references/template.md").decode()
        theme = package.read("insurance-card-widget/references/theme.md").decode()
        palettes = {k: [a, b] for k, a, b in re.findall(
            r"\| (\w+) \| (#[A-F0-9]{6})/(#[A-F0-9]{6}) \|", theme)}
        assets = {k: "data:image/png;base64," + b64encode(package.read(
            f"insurance-card-widget/assets/{k}.png")).decode() for k in palettes}
    html = template.split("```html\n")[1].split("```")[0]
    with sync_playwright() as api:
        browser = api.chromium.launch(executable_path=which("chromium"))
        page = browser.new_page(device_scale_factor=2, offline=True)
        requests = []
        page.on("request", lambda request: requests.append(request.url))
        page.set_content("""<style>body{margin:0}main{width:100vw;height:100vh}</style>
                            <main></main>""" + html)
        page.evaluate("a=>window.assets=a", assets)
        page.evaluate("""data=>{
          window.data=data
          data.theme=resolveTheme('#003B71','#FF5011')
          window.render=d=>paint(document.querySelector('main'),d,new Date(2026,11,17),
                                 (key,target)=>window.action=[key,target],assets)
        }""", DATA)
        root = page.locator("main")
        for name, height in SIZES.items():
            page.set_viewport_size(dict(width=380, height=height))
            assert page.evaluate("render(data)"), name
            assert "Due in 24 days" in root.inner_text() and "10 Jan 2027" in root.inner_text()
            assert root.locator("img").count() == 1
            assert root.locator(".facts").count() == int(name != "wide"), name
            assert "DEMO-118" in root.inner_text()
            if name != "wide":
                assert "30 Sep 2027" in root.inner_text() and "THB 6,200" in root.inner_text()
            if name in ("square", "tall"):
                assert root.locator("button").all_text_contents() == (
                    ["Web chat", "Call assistance", "Claims", "Roadside"] +
                    (["Email", "Website"] if name == "tall" else []))
            root.locator("button").first.click()
            assert page.evaluate("action") == ["chat", "https://example.org/chat"]
            page.screenshot(path=output / f"sim-{name}.png", omit_background=True)
            print(name, root.inner_text().splitlines())
            assert page.evaluate("render({...data,restricted:true})")
            assert root.inner_text().splitlines() == ["Reminder", "24 days"]
            assert "003B71" not in root.inner_html() and root.locator("svg,img,button").count() == 0
            assert page.evaluate("render({label:'Reminder',theme:resolveTheme('#00564F','#91EBD6')})")
            assert root.locator("button,section").count() == 0
        for width, height in [(320, 275), (380, 364), (380, 645), (380, 175), (380, 364)]:
            page.set_viewport_size(dict(width=width, height=height))
            page.evaluate("document.documentElement.style.fontSize='125%'")
            ok = page.evaluate("render(data)")
            assert ok or (height == 175 and root.inner_text() == "")
            if ok:
                assert root.locator(".policy b").text_content() == DATA["policyNumber"]
                assert root.evaluate("e=>e.scrollHeight<=e.clientHeight && e.scrollWidth<=e.clientWidth")
                assert root.locator("button").count() and "10 Jan 2027" in root.inner_text()
        assert page.evaluate("""render({...data,cap:{},candidates:data.candidates.slice(1,2),
                                 label:'<svg onload=alert(1)>'})""")
        assert "<svg onload" in root.inner_text() and "+12025550149" in root.inner_text()
        assert not root.locator("button,[onload]").count()
        assert page.evaluate("render({...data,due:'2026-12-17',motif:'home',theme:resolveTheme('#00564F','#91EBD6')})")
        assert "Due today" in root.inner_text()
        assert root.evaluate("e=>getComputedStyle(e).backgroundColor") == "rgb(0, 86, 79)"
        page.set_viewport_size(dict(width=380, height=175))
        page.evaluate("document.documentElement.style.fontSize='100%'")
        assert page.evaluate("render(data)")
        assert root.locator("img").count() == 1 and "DEMO-118" in root.inner_text()
        assert root.evaluate("e=>getComputedStyle(e).backgroundColor") == "rgb(0, 59, 113)"
        check_policy(page, root, args.review, output)
        assert page.evaluate("""() => {
          const card=document.querySelector('main')
          return paint(card,data,new Date(),()=>{},{motor:'https://example.invalid/a.png'})
                 && !!card.querySelector('svg') && !card.querySelector('img')
        }""")
        check_actions(page, root, output)
        gallery(page, palettes, args.review, output)
        assert not requests, requests
        browser.close()


if __name__ == "__main__":
    main()
