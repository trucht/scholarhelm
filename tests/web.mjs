import assert from 'node:assert/strict'
import fs from 'node:fs'
import vm from 'node:vm'
import {Buffer} from 'node:buffer'
const html=fs.readFileSync('output/dev/index.html','utf8')
assert(!/<(?:link|script|img|iframe)[^>]+\s(?:href|src)="https?:/i.test(html))
assert(!/\b(fetch|XMLHttpRequest|sendBeacon|localStorage|sessionStorage)\b/.test(html))
assert(!/%%[A-Z]+%%/.test(html))
const nodes=new Map()
class Element{
 constructor(tag=''){this.tag=tag;this.value='';this.children=[];this.dataset={};this.textContent='';this.hidden=false}
 set id(x){nodes.set(x,this)}
 setAttribute(k,v){this[k]=v}
 add(o){if(!this.children.length)this.value=o.value;this.append(o)}
 append(...items){this.children.push(...items)}
 focus(){}scrollIntoView(){}select(){}
}
for(const [_,id] of html.matchAll(/\sid="([^"]+)"/g)){
 assert(!nodes.has(id),id)
 new Element().id=id
}
const get=x=>{assert(nodes.has(x),x);return nodes.get(x)}
const tabs=[...html.matchAll(/data-tab="([^"]+)"/g)].map(m=>{const e=new Element();e.dataset.tab=m[1];return e})
const document={getElementById:get,createElement:t=>new Element(t),querySelectorAll:q=>tabs}
const Option=class{constructor(name,value){this.value=value}}
const context=vm.createContext({document,Option,TextDecoder,atob})
const run=code=>vm.runInContext(code,context,{timeout:2500})
run(html.match(/<script>([\s\S]*?)<\/script>/)[1])
for (const id of ['tip','bug','idea']) assert.equal(typeof get(id+'Copy').onclick, 'function')
assert(html.includes('Download plugin ZIP'))
assert.equal(get('cases').children.length,11)
assert.equal(get('task').children.length,10)
assert(!get('questions').value.includes('Cốt lõi'))
assert.equal(run('rate("0","0")'),'Chưa đo')
assert.equal(run('rate("4","3")'),'Kiểm tra số liệu')
assert.equal(run('rate("1","2")'),'1/2 · 50%')
get('mode').value='one';get('area').value='study';get('award').value='Q'
get('mode').onchange();get('ask').onclick()
assert.match(get('prompt').value,/Chỉ xét Q/)
assert.match(get('prompt').value,/Chỉ khi mình đồng ý rõ ràng/)
assert.match(get('prompt').value,/kiểm tra lịch tương đương/)
assert.match(get('prompt').value,/học tại châu Á/)
get('mode').value='open';get('area').value='origin';get('ask').onclick()
assert(!get('prompt').value.includes('Chỉ xét Q'))
assert.match(get('prompt').value,/không giới hạn nơi học/)
get('area').value='ask';get('ask').onclick()
assert.match(get('prompt').value,/Đợi mình trả lời/)
get('experience').value='Dự báo tồn kho'
get('residence').value='Malaysia'
get('area').value='study'
get('ask').onclick()
assert.match(get('prompt').value,/đối tác của từng bên/)
assert.match(get('prompt').value,/Nơi cư trú — Malaysia/)
assert.doesNotMatch(get('prompt').value,/Quốc tịch —|song phương/)
get('home').value='Việt Nam'
get('ask').onclick()
assert.match(get('prompt').value,/Quốc tịch — Việt Nam/)
assert.match(get('prompt').value,/song phương/)
assert.match(get('prompt').value,/thực tập/)
get('mode').value='one'
get('ask').onclick()
assert.match(get('prompt').value,/Chỉ xét Q/)
assert.doesNotMatch(get('prompt').value,/song phương|doanh nghiệp|thực tập/)
for(const [kind,part] of [['deeper','nguồn chưa rà'],['fit','Xếp lại'],['verify','Mở lại'],['short','Rút gọn']]){
 get('retryKind').value=kind
 get('retry').onclick()
 assert(get('prompt').value.includes(part))
 assert.match(get('prompt').value,/Giữ nguyên.*một quỹ/)
 assert.doesNotMatch(get('prompt').value,/Malaysia|Dự báo tồn kho|Việt Nam/)
}
const meters=get('rates').children
assert.equal(meters.filter(n=>n.className==='grid').length,6)
for (const n of [4,6]){
 const [good,rated]=meters[n].children.map(el=>el.children[0])
 good.value='3';rated.value='4';rated.oninput()
 assert.equal(meters[n+1].textContent,'3/4 · 75%')
 rated.value='0';good.value='0';good.oninput()
 assert.equal(meters[n+1].textContent,'Chưa đo')
}
tabs[1].onclick()
get('nomination').value='2028-01-25';get('fund').value='2028-02-15';get('fund').onchange()
assert.match(get('first').textContent,/25\/01\/2028/)
get('coach').onclick()
assert.match(get('prompt').value,/xin phép riêng/)
get('demo').onclick();get('line0').value='<script>bad</script>@@next@@'
get('show').onclick()
const deck=get('preview').srcdoc
assert(deck.includes('&lt;script&gt;bad&lt;/script&gt;@@next@@'))
assert.equal(deck.match(/<section /g).length,6)
const pages=Array.from({length:6},()=>({classList:{toggle(){}},querySelector(){return {textContent:'Demo'}}}))
const prev={},next={},print={}
let onkey
const screen=vm.createContext({window:{scrollTo(){}},document:{
 querySelectorAll:()=>pages,querySelector:q=>({'#prev':prev,'#next':next,'#print':print})[q],
 addEventListener(k,callback){onkey=callback},body:{classList:{add(){}}}}})
vm.runInContext(deck.match(/<script>([\s\S]*?)<\/script>/)[1],screen)
assert(prev.disabled)
next.onclick();assert(!prev.disabled)
onkey({key:'End',preventDefault(){}});assert(next.disabled)
assert.equal(Buffer.from(html.match(/application\/zip;base64,([^"]+)/)[1],'base64').subarray(0,2).toString(),'PK')
get('getGuide').onclick()
assert.equal(get('setup').open,true)
assert.equal(typeof get('guideCopy').onclick,'function')
const guide=fs.readFileSync('ScholarHelm.txt','utf8')
const content=html.match(/<textarea id="chatGuide"[^>]*>([^<]+)<\/textarea>/)[1]
assert.equal(content.replaceAll('&amp;', '&').replaceAll('&lt;', '<').replaceAll('&gt;', '>').replaceAll('&#x27;', "'").replaceAll('&quot;', '"'),guide)
assert(html.includes('See Minh’s conversation'))
const samples=JSON.parse(fs.readFileSync('eval/feedback.json','utf8'))
get('previewVersion').dataset.version=JSON.parse(fs.readFileSync('plugin.json','utf8')).version
assert(get('copyReport').disabled)
get('context').value='PRIVATE-CONTEXT'
get('home').value='PRIVATE-PROFILE'
get('prompt').value='PRIVATE-CHAT'
for(const row of samples){
 get('reportKind').value=row.id
 get('firstRating').value='partly'
 get('repeatCount').value='2'
 get('nextRating').value='no'
 get('reportKind').onchange()
 const draft=get('shortReport').value
 assert(draft.includes(row.issue))
 assert(draft.includes(get('previewVersion').dataset.version))
 assert(!draft.includes('PRIVATE'))
 assert.match(draft,/Resolved in the next reply — no/)
 get('repeatCount').value='0'
 get('repeatCount').onchange()
 assert.equal(get('nextRating').disabled,true)
 assert.equal(get('nextRating').value,'')
 assert.doesNotMatch(get('shortReport').value,/Resolved/)
 get('reviewKind').value=row.id
 get('reviewKind').onchange()
 assert.match(get('verdict').textContent,/Chưa đủ/)
 for(const [i,key] of ['prompt','followup','control'].entries()){
  assert.equal(get('reviewQuestion'+i).value,row[key])
  get('grade'+i+'0').value='pass'
  get('grade'+i+'1').value='pass'
 }
 const score=()=>{get('grade00').onchange();return get('verdict').textContent}
 assert.match(score(),/Chưa tái hiện/)
 get('grade00').value='fail'
 assert.match(score(),/khắc phục/)
 get('grade20').value='fail'
 assert.match(score(),/đối chứng cũ/)
 get('grade21').value='fail'
 assert.match(score(),/Cần sửa tiếp/)
}
assert.equal(run("reportText('bad','partly','2','no')"),'')
assert.doesNotMatch(run("reportText('fit','PRIVATE','PRIVATE','PRIVATE')"),/PRIVATE/)
console.log('Offline JS checks passed with a minimal DOM simulation.')
