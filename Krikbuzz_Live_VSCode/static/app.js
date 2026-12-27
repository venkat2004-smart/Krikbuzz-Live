async function getJSON(url){const r=await fetch(url);return r.json()}
async function refresh(){
 const s=await getJSON('/api/state');
 document.getElementById('status').textContent=s.status;
 document.getElementById('score').textContent=s.score;
 document.getElementById('wickets').textContent=s.wickets;
 document.getElementById('overs').textContent=s.overs;
 document.getElementById('recent').innerHTML=s.recent.map(x=>`<div class="delivery">${x.over}.${x.ball} — ${x.event} (${x.runs} run${x.runs===1?'':'s'}) · ${x.batter} / ${x.bowler}</div>`).join('') || 'No deliveries yet';
}
document.getElementById('nextBall').onclick=async()=>{await fetch('/api/next-ball',{method:'POST'});refresh()};
document.getElementById('askForm').onsubmit=async e=>{e.preventDefault();const question=document.getElementById('question').value;const r=await fetch('/api/ai-commentary',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({question})});const d=await r.json();document.getElementById('answer').textContent=d.answer};
document.getElementById('predictionForm').onsubmit=async e=>{e.preventDefault();const body={username:document.getElementById('username').value,winner:document.getElementById('winner').value};const r=await fetch('/api/predictions',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify(body)});document.getElementById('predictionResult').textContent=(await r.json()).message||'Could not save';};
async function loadChat(){const rows=await getJSON('/api/chat');document.getElementById('chatMessages').innerHTML=rows.map(x=>`<div class="chatline"><b>${escapeHTML(x.username)}:</b> ${escapeHTML(x.message)}</div>`).join('')}
function escapeHTML(s){return String(s).replace(/[&<>"']/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]))}
document.getElementById('chatForm').onsubmit=async e=>{e.preventDefault();await fetch('/api/chat',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({username:document.getElementById('chatName').value,message:document.getElementById('chatMessage').value})});document.getElementById('chatMessage').value='';loadChat()};
refresh();loadChat();setInterval(()=>{refresh();loadChat()},5000);
