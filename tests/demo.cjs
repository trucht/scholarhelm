// Capture the offline example and real exported slides. Only fictional data.
const {chromium} = require('playwright-core')
const fs = require('node:fs')
const assert = require('node:assert/strict')
const dir = 'output/demo/'
async function run(browser) {
  fs.mkdirSync(dir,{recursive:true})
  const page = await browser.newPage({viewport:{width:1280,height:800},offline:true})
  const files = {'/':'docs/index.html','/slides':'examples/minh.html'}
  await page.route('**/*',route=>{
    const url = new URL(route.request().url())
    if(url.origin !== 'https://scholarhelm.test' || !files[url.pathname]) return route.abort()
    return route.fulfill({contentType:'text/html; charset=utf-8',body:fs.readFileSync(files[url.pathname])})
  })
  let frames = 0
  const cuts = []
  async function shot(seconds) {
    const name = String(frames++).padStart(3,'0')+'.jpg'
    await page.screenshot({path:dir+name,quality:94})
    cuts.push([name,seconds])
  }
  async function focus(selector, seconds) {
    const y = await page.locator(selector).evaluate(el=>el.getBoundingClientRect().top)
    for(let i=1;i<=12;i++){
      await page.evaluate(d=>scrollBy(0,d),Math.round((y-80)/12))
      await shot(1/15)
    }
    await shot(seconds-.8)
  }
  await page.goto('https://scholarhelm.test/')
  await page.hover('#example > summary')
  await shot(2)
  await page.click('#example > summary')
  await focus('.story',6)
  await focus('.story .reply',9)
  await page.locator('.story details').last().locator('summary').click()
  await focus('.story details:last-child',7)
  await page.goto('https://scholarhelm.test/slides')
  for(let i=0;i<6;i++){
    if(i) await page.click('#next')
    await page.mouse.move(0,0)
    assert.equal(await page.locator('section.selected').getAttribute('aria-label'),(i+1)+' / 6')
    assert(await page.evaluate(()=>document.querySelector('nav').getBoundingClientRect().bottom<=innerHeight))
    if(i===2) await page.screenshot({path:dir+'shortlist.png'})
    if(i===5) await page.screenshot({path:dir+'action.png'})
    await shot(6)
  }
  fs.writeFileSync(dir+'cuts.json',JSON.stringify(cuts))
}
chromium.launch({channel:'chrome'}).then(async browser=>{
  try { await run(browser) } finally { await browser.close() }
}).catch(e=>{console.error(e);process.exitCode=1})
