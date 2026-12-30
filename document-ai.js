const words=s=>new Set((s.toLowerCase().match(/[\p{L}\p{N}]+/gu)||[]).filter(w=>w.length>2 && !['how','long','does','the','for','and','are','can','this','what','when'].includes(w)))
function search(){
 const terms=words(document.querySelector('input').value)
 const ranked=document.querySelector('textarea').value.split('\n').map((text,i)=>{
   const tokens=words(text)
   const hits=[...terms].filter(w=>tokens.has(w)).length
   return {text,line:i+1,score:hits/Math.sqrt(Math.max(1,tokens.size))}
 }).filter(x=>x.score>0).sort((a,b)=>b.score-a.score)
 document.querySelector('output').textContent=ranked.length?ranked.slice(0,2).map(x=>'Line '+x.line+' · '+x.text).join('\n'):'No matching passage. Try a different term or ask support.'
}
document.querySelector('form').onsubmit=e=>{e.preventDefault();search()}
document.querySelector('textarea').oninput=search
search()
