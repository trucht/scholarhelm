// Count plain-text tokens with a local, verified o200k_base vocabulary.
// Usage: node tools/measure.mjs /path/to/o200k_base.tiktoken FILE [FILE ...]
// Reference: https://github.com/openai/tiktoken/blob/main/tiktoken_ext/openai_public.py
import fs from 'node:fs'
import {createHash} from 'node:crypto'
const bytes = fs.readFileSync(process.argv[2])
if (createHash('sha256').update(bytes).digest('hex') !== '446a9538cb6c348e3516120d7c08b09f57c36495e2acfffe59a5bf8b0cfb1a2d') throw Error('Expected the official o200k_base.tiktoken file.')
const ranks = new Map(bytes.toString().trim().split('\n').map(line => {
  const [code, rank] = line.split(' ')
  return [Buffer.from(code,'base64').toString('latin1'),Number(rank)]
}))
const re = /[^\r\n\p{L}\p{N}]?[\p{Lu}\p{Lt}\p{Lm}\p{Lo}\p{M}]*[\p{Ll}\p{Lm}\p{Lo}\p{M}]+(?:'[sStTdDmM]|'[lL][lL]|'[vV][eE]|'[rR][eE])?|[^\r\n\p{L}\p{N}]?[\p{Lu}\p{Lt}\p{Lm}\p{Lo}\p{M}]+[\p{Ll}\p{Lm}\p{Lo}\p{M}]*(?:'[sStTdDmM]|'[lL][lL]|'[vV][eE]|'[rR][eE])?|\p{N}{1,3}| ?[^\s\p{L}\p{N}]+[\r\n/]*|\s*[\r\n]+|\s+(?!\S)|\s+/gu
function count(input) {
  const words = input.match(re) || []
  if(words.join('') !== input) throw Error('Unmatched text')
  let sum=0
  for(const word of words){
    const bytes=Buffer.from(word,'utf8').toString('latin1')
    if(ranks.has(bytes)){sum++;continue}
    const parts=bytes.split('')
    while(parts.length>1){
      let best=Infinity, at=-1
      for(let i=0;i<parts.length-1;i++){
        const rank=ranks.get(parts[i]+parts[i+1])
        if(rank<best){best=rank; at=i}
      }
      if(at<0) break
      parts.splice(at,2,parts[at]+parts[at+1])
    }
    sum+=parts.length
  }
  return sum
}
for(const file of process.argv.slice(3)) console.log(count(fs.readFileSync(file,'utf8')),file)
