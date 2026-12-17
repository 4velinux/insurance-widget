// Developer build only. Use the widget's own vector renderer as the PNG master.
import { execFileSync } from 'node:child_process'
import { readFileSync, writeFileSync } from 'node:fs'
import { runInNewContext } from 'node:vm'

const skill = new URL('../../plugins/insurance-card-widget/skills/insurance-card-widget/', import.meta.url)
const template = readFileSync(new URL('references/template.md', skill), 'utf8')
const script = template.split('<script>')[1].split('</script>')[0]
const { motifs, symbolSVG } = runInNewContext(script + '\n;({motifs,symbolSVG})')
for (const key of Object.keys(motifs)) {
  const png = execFileSync('rsvg-convert', ['--zoom', '3'], { input: symbolSVG(key, '#FFFFFF') })
  writeFileSync(new URL('assets/' + key + '.png', skill), png)
}
