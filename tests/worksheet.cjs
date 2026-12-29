// Visual tests for the public build. Serve only this fixture and block external requests.
const {chromium} = require('playwright-core')
const assert = require('node:assert/strict')
const fs = require('node:fs')
const url = 'https://scholarhelm.test/'
const html = fs.readFileSync('output/dev/index.html', 'utf8')
const dir = 'output/preview/'
const cases = JSON.parse(fs.readFileSync('eval/feedback.json', 'utf8'))
const profile = {
  level:'Thạc sĩ · 2027', subject:'Khoa học dữ liệu', experience:'Dự báo nhu cầu bán lẻ',
  home:'Việt Nam', residence:'Việt Nam', support:'Học bổng toàn phần',
  limits:'Học bằng tiếng Anh, chưa chọn trường'
}
async function run(browser,width){
  const mobile = width < 600
  const page = await browser.newPage({
    viewport:{width,height:1800}, locale:'vi-VN', colorScheme:'dark', offline:true
  })
  const errors = []
  page.on('pageerror',error=>errors.push(error.message))
  // An offline context also covers the sandboxed slide frame without injecting a service worker shim.
  await page.route('**/*',route=>{
    if(route.request().url()===url)return route.fulfill({contentType:'text/html; charset=utf-8',body:html})
    errors.push('Unexpected request')
    return route.abort()
  })
  await page.goto(url)
  async function preview(name,selector){
    await page.mouse.move(2,2)
    assert(await page.evaluate(()=>document.documentElement.scrollWidth <= innerWidth))
    const box = await page.locator(selector).boundingBox()
    await page.screenshot({path:dir+name+'.png',clip:{x:0,y:0,width,height:Math.ceil(box.y+box.height+14)}})
  }
  await page.selectOption('#area','study')
  for(const [id,value] of Object.entries(profile))await page.fill('#'+id,value)
  await page.click('#discover h1')
  if(mobile)await preview('mobile','#discover .split > .box')
  else await preview('worksheet','#discover .split')
  await page.click('#ask')
  assert.match(await page.inputValue('#prompt'),/Dự báo nhu cầu bán lẻ/)
  await page.click('[data-tab="feedback"]')
  for(const [id,value] of Object.entries({reportKind:'discovery',firstRating:'partly',repeatCount:'2',nextRating:'no'})){
    await page.selectOption('#'+id,value)
  }
  await page.click('#feedback h1')
  if(!mobile)await preview('feedback','#feedback > .box')
  const draft = await page.inputValue('#shortReport')
  assert.match(draft,/discovery/)
  for(const value of Object.values(profile))assert(!draft.includes(value))
  await page.selectOption('#repeatCount','0')
  assert(await page.isDisabled('#nextRating'))
  assert.doesNotMatch(await page.inputValue('#shortReport'),/Resolved/)
  await page.click('[data-tab="quality"]')
  assert(await page.evaluate(()=>document.documentElement.scrollWidth <= innerWidth))
  for(const item of cases){
    await page.selectOption('#reviewKind',item.id)
    assert.equal(await page.inputValue('#reviewQuestion0'),item.prompt)
    assert.match(await page.innerText('#verdict'),/Chưa đủ/)
    for(const step of [0,1,2]){
      await page.selectOption('#grade'+step+'0',step===0?'fail':'pass')
      await page.selectOption('#grade'+step+'1','pass')
    }
    assert.match(await page.innerText('#verdict'),/khắc phục/)
    await page.selectOption('#grade21','fail')
    assert.match(await page.innerText('#verdict'),/Cần sửa tiếp/)
  }
  assert.deepEqual(errors,[])
  await page.close()
}
async function main(){
  fs.mkdirSync(dir,{recursive:true})
  const browser = await chromium.launch({channel:'chrome',headless:true})
  try{
    await run(browser,1064)
    await run(browser,390)
  }finally{await browser.close()}
}
main().catch(error=>{console.error(error);process.exitCode=1})
