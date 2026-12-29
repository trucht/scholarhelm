// Capture the scripted conversation and real exported slides. Only fictional data.
const {chromium} = require('playwright-core')
const fs = require('node:fs')
const assert = require('node:assert/strict')
const dir = 'output/demo/'
async function run(browser) {
  fs.mkdirSync(dir,{recursive:true})
  const page = await browser.newPage({viewport:{width:1280,height:800},offline:true})
  const files = {'/slides':'examples/minh.html'}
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
  await page.setContent(`<style>
    *{box-sizing:border-box}body{margin:0;background:#faf9f4;color:#173c34;font:24px/1.42 system-ui}
    main{width:990px;margin:auto}header{padding:26px 0;border-bottom:1px solid #ccdad1;font-weight:700}
    small{float:right;color:#775139;font-size:17px;padding-top:7px}
    article{padding:21px 28px;margin:20px 0;border-radius:24px;max-width:88%;white-space:pre-line}
    article.user{margin-left:auto;background:#e3efe8}
    b{display:block;font-size:18px;margin-bottom:7px;color:#285e50}
    </style><main><header>ScholarHelm <small>MINH · SAMPLE CONVERSATION</small></header><div></div></main>`)
  const scenes=[
    ['I want a fully funded master’s in Asia. I haven’t picked a school yet.',
     'What’s one project you’d like to keep working on during your master’s?',
     'I study computer science. I’m helping a grocery store predict how much stock to order.'],
    ['I’d start with applied data science. You could turn a forecast into a weekly order for a shop owner. Which country are you a citizen of? That affects which awards we can check.',
     'Vietnam. I’m graduating in June 2027. My GPA is 3.62/4 and I have two referees.'],
    ['I’d investigate three options.\n\nAIT · Data Science and AI — King’s Scholarship\nNDHU · Applied AI — TaiwanICDF\nKAUST · Computer Science — KAUST Fellowship\n\nAsk AIT about applying before graduation. NDHU has two applications. KAUST needs a third referee.',
     'Still too academic. I want to build something a shop can use.'],
    ['I’d focus on AIT and NDHU. Ask both about projects with local retailers. This week, test your forecast against last week’s sales and chart the difference.',
     'Please save a private HTML summary of our shortlist and next steps here. Leave out my grades.',
     'Your six slides are ready. You can keep asking questions here.\n\n↓  Open my plan  ·  HTML']
  ]
  for(const [i,scene] of scenes.entries()){
    await page.locator('main div').evaluate(el=>el.replaceChildren())
    for(const [j,line] of scene.entries()){
      await page.evaluate(([who,line])=>{
        const article=document.createElement('article'),b=document.createElement('b')
        if(who==='Minh')article.className='user'
        b.textContent=who
        article.append(b,line)
        document.querySelector('main div').append(article)
      },[(j+(i?1:0))%2?'ScholarHelm':'Minh',line])
      assert(await page.evaluate(()=>document.body.scrollHeight<=innerHeight))
      await shot([[3,3,4],[6,4],[8,4],[6,4,3]][i][j])
    }
  }
  await page.goto('https://scholarhelm.test/slides')
  for(let i=0;i<6;i++){
    if(i) await page.click('#next')
    await page.mouse.move(0,0)
    assert.equal(await page.locator('section.selected').getAttribute('aria-label'),(i+1)+' / 6')
    assert(await page.evaluate(()=>document.querySelector('nav').getBoundingClientRect().bottom<=innerHeight))
    if(i===2) await page.screenshot({path:dir+'shortlist.png'})
    if(i===5) await page.screenshot({path:dir+'action.png'})
    await shot([2,2,3,2,2,4][i])
  }
  assert.equal(cuts.reduce((sum,cut)=>sum+cut[1],0),60)
  assert.equal(await page.locator('input,textarea,select').count(),0)
  fs.writeFileSync(dir+'cuts.json',JSON.stringify(cuts))
}
chromium.launch({channel:'chrome'}).then(async browser=>{
  try { await run(browser) } finally { await browser.close() }
}).catch(e=>{console.error(e);process.exitCode=1})
