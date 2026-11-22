#!/usr/bin/env python3
"""Build a single reader page from claims statements: play a film and see what it is claiming at that moment.

usage: reader.py --media demo/media.json [--checks <spot-check.json>] <statement.json>... > demo/reader.html

The page uses only what the statements say. While the film plays it lists the claims whose time ranges include the
current moment. A withdrawn claim is shown with the reason and with what the publisher says instead; a claim that
follows a withdrawal in another work links to that moment of the other film, and back.

media.json maps an edition URL to an address the file can be played from. It is not part of any statement, and the
page does not check that what plays is the file the statement names: for that, run validate.py --file.
"""
import html, json, sys

sys.path.insert(0, __file__.rsplit("/", 1)[0])
from validate import load_json, validate  # noqa: E402

PAGE = r"""<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>What is this film claiming now?</title>
<style>
:root{--bg:#f6f4ee;--ink:#1b2233;--soft:#5b6477;--line:#d6d2c4;--card:#fffdf7;--lapis:#1f3a8a;--warn:#8a2a16;--warnbg:#fbe9e2;--gold:#8a6a12}
@media (prefers-color-scheme:dark){:root{--bg:#0e1424;--ink:#e9e6da;--soft:#a0a8bb;--line:#2a3350;--card:#151c31;--lapis:#9db4ff;--warn:#ffb4a0;--warnbg:#3a1a14;--gold:#e0c36a}}
*{box-sizing:border-box}body{margin:0;background:var(--bg);color:var(--ink);font:15px/1.5 system-ui,sans-serif}
main{max-width:1200px;margin:0 auto;padding:20px 16px 60px}h1{font:600 22px/1.2 Georgia,serif;margin:0 0 4px}
h2{font:600 16px/1.3 Georgia,serif;margin:0 0 8px}p{margin:6px 0}a{color:var(--lapis)}
.note{font-size:13px;color:var(--soft)}.bar{display:flex;flex-wrap:wrap;gap:8px;margin:14px 0}
button{font:inherit;color:inherit;background:var(--card);border:1px solid var(--line);border-radius:6px;padding:6px 10px;cursor:pointer}
button[aria-pressed=true]{border-color:var(--lapis);color:var(--lapis);font-weight:600}
.grid{display:grid;gap:20px;grid-template-columns:minmax(0,1fr)}@media(min-width:900px){.grid{grid-template-columns:minmax(0,3fr) minmax(0,2fr)}}
video{width:100%;background:#000;border-radius:6px;aspect-ratio:16/9}
.card{background:var(--card);border:1px solid var(--line);border-radius:8px;padding:12px;margin:8px 0}
.card.w{border-color:var(--warn);background:var(--warnbg)}
.tag{display:inline-block;font-size:12px;border:1px solid var(--line);border-radius:10px;padding:0 8px;margin-right:6px}
.tag.w{border-color:var(--warn);color:var(--warn);font-weight:600}.tag.t{font-family:ui-monospace,monospace;cursor:pointer}
.say{font-family:Georgia,serif;font-size:16px}.w .say{text-decoration:line-through;text-decoration-color:var(--warn)}
.instead{border-left:3px solid var(--gold);padding-left:10px;margin-top:8px}
.list{max-height:70vh;overflow:auto}.list .card{cursor:pointer}.list .card.on{outline:2px solid var(--lapis)}
textarea{width:100%;min-height:120px;font:12px ui-monospace,monospace;background:var(--card);color:var(--ink);border:1px solid var(--line)}
label{margin-right:12px}input[type=text]{width:100%;font:inherit;background:var(--card);color:var(--ink);border:1px solid var(--line);border-radius:4px;padding:4px}
</style></head><body><main>
<h1>What is this film claiming now?</h1>
<p class="note">Built from the publisher's claims statements only. <strong>Unsigned draft.</strong> __LIMITS__</p>
<div class="bar" id="films"></div>
<div class="bar"><button id="tabWatch" aria-pressed="true">Watch</button><button id="tabCheck" aria-pressed="false">Check sheet (__NCHECKS__)</button></div>
<div class="grid">
 <div>
  <video id="v" controls preload="metadata"></video>
  <p class="note" id="mediaNote"></p>
  <h2 id="nowH">At this moment the film claims</h2>
  <div id="now"></div>
 </div>
 <div>
  <div id="watchPane"><h2>Every claim this file makes</h2><p class="note" id="count"></p><div class="list" id="all"></div></div>
  <div id="checkPane" hidden><h2>Ten moments to confirm</h2>
   <p class="note">An AI model compared these with the file and wrote what it found. Press a time, watch, and say whether you agree. Nothing is sent anywhere: copy the text at the bottom back to whoever keeps the record.</p>
   <p><label>Your name, as it should be recorded <input type="text" id="who"></label></p>
   <div id="checks"></div><h2>Your answers</h2><textarea id="out" readonly></textarea></div>
 </div>
</div>
</main>
<script id="data" type="application/json">__DATA__</script>
<script>
const D=JSON.parse(document.getElementById('data').textContent),v=document.getElementById('v');
const $=id=>document.getElementById(id),esc=s=>String(s).replace(/[&<>"]/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]));
const hms=ms=>{const s=Math.floor(ms/1000);return Math.floor(s/3600)+':'+String(Math.floor(s%3600/60)).padStart(2,'0')+':'+String(s%60).padStart(2,'0')};
const safe=u=>/^https?:\/\//.test(u||'')?u:'#';
let cur=null,pending=null;
const byUrl=Object.fromEntries(D.films.map(f=>[f.edition.url,f]));
// A withdrawal in one film, and the later claims that say they follow it.
const followers={};D.films.forEach(f=>f.claims.forEach(c=>(c.related||[]).forEach(r=>{(followers[r.edition+'|'+r.id]??=[]).push({film:f,claim:c,rel:r})})));
function jump(url,ms){if(!byUrl[url])return;if(cur!==byUrl[url]){pending=ms;show(byUrl[url])}else{v.currentTime=ms/1000;v.play().catch(()=>{})}}
function srcs(c){return (c.sources||[]).filter(s=>s.citation).map(s=>s.uri?`<a href="${esc(safe(s.uri))}" target="_blank" rel="noopener">${esc(s.citation)}</a>`:esc(s.citation)).join('; ')}
function checkedBy(c){const t=(c.trail||[]).map(e=>e.actor.type);return t.length?('Checked by: '+[...new Set(t)].join(', ')+(t.includes('person')?'':' — no person')):'No checking recorded'}
function card(f,c,full){
  const w=c.position==='withdrawn',cor=w&&c.replacedBy?(f.corrections||[]).find(x=>x.id===c.replacedBy):null;
  let h=`<div class="card ${w?'w':''}" data-id="${esc(c.id)}"><span class="tag ${w?'w':''}">${w?'WITHDRAWN by the publisher':esc(c.position)}</span>`;
  h+=(c.where||[]).slice(0,full?99:3).map(r=>`<span class="tag t" data-ms="${r.startMs}">${hms(r.startMs)}–${hms(r.endMs)}</span>`).join('')+((c.where||[]).length>3&&!full?'…':'');
  h+=`<p class="say">${esc(c.assertion)}</p>`;
  if(!full)return h+'</div>';
  if(w)h+=`<p><strong>The film still shows this. The publisher no longer says it.</strong> ${esc(c.caveat||'')}</p>`;
  else if(c.caveat)h+=`<p>${esc(c.caveat)}</p>`;
  if(cor)h+=`<div class="instead"><strong>Instead (not in the film):</strong> <span class="say" style="text-decoration:none">${esc(cor.assertion)}</span><br><span class="note">Source: ${srcs(cor)}</span></div>`;
  if(!w&&srcs(c))h+=`<p class="note">Source: ${srcs(c)}</p>`;
  h+=`<p class="note">${checkedBy(c)}</p>`;
  (c.related||[]).forEach(r=>{const o=byUrl[r.edition],oc=o&&o.claims.find(x=>x.id===r.id);
    h+=`<p>${r.relation==='follows-withdrawal'?'Written after a withdrawal in an earlier film':esc(r.relation)}: ${esc(r.note||'')} `+(oc&&oc.where[0]?`<button data-url="${esc(r.edition)}" data-ms="${oc.where[0].startMs}">See the withdrawn claim in “${esc(o.edition.title)}” at ${hms(oc.where[0].startMs)}</button>`:`<span class="note">(${esc(r.id)}; that film's statement is not loaded here, so this link is unchecked)</span>`)+'</p>'});
  (followers[f.edition.url+'|'+c.id]||[]).forEach(x=>{h+=`<p>A later film takes this up: <button data-url="${esc(x.film.edition.url)}" data-ms="${x.claim.where[0]?x.claim.where[0].startMs:0}">“${esc(x.film.edition.title)}” at ${x.claim.where[0]?hms(x.claim.where[0].startMs):'—'}</button></p>`});
  return h+'</div>';
}
function wire(el){el.querySelectorAll('[data-url]').forEach(b=>b.onclick=e=>{e.stopPropagation();jump(b.dataset.url,+b.dataset.ms)});
  el.querySelectorAll('.tag.t').forEach(b=>b.onclick=e=>{e.stopPropagation();v.currentTime=b.dataset.ms/1000;v.play().catch(()=>{})})}
let lastKey='';
function now(){if(!cur)return;const ms=v.currentTime*1000,on=cur.claims.filter(c=>(c.where||[]).some(r=>ms>=r.startMs&&ms<r.endMs));
  const key=on.map(c=>c.id).join(',');if(key===lastKey)return;lastKey=key;
  $('now').innerHTML=on.length?on.sort((a,b)=>(b.position==='withdrawn')-(a.position==='withdrawn')).map(c=>card(cur,c,true)).join(''):'<p class="note">Nothing in the statement is placed at this moment.</p>';wire($('now'));
  document.querySelectorAll('#all .card').forEach(e=>e.classList.toggle('on',on.some(c=>c.id===e.dataset.id)))}
function show(f){cur=f;lastKey='x';document.querySelectorAll('#films button').forEach(b=>b.setAttribute('aria-pressed',b.dataset.url===f.edition.url));
  const m=D.media[f.edition.url];v.src=m||'';$('mediaNote').innerHTML=(m?'Playing from the publisher\'s site. ':'No playable address for this film. ')+`This page does not check that what plays is the file the statement names (SHA-256 ${esc(f.subject[0].digest.sha256.slice(0,12))}…). <a href="${esc(safe(f.edition.url))}" target="_blank" rel="noopener">Edition page</a>`;
  const cs=[...f.claims].sort((a,b)=>((a.where[0]||{}).startMs??1e15)-((b.where[0]||{}).startMs??1e15));
  $('count').textContent=`${f.claims.length} claims; ${f.claims.filter(c=>c.position==='withdrawn').length} withdrawn and still shown by the file.`;
  $('all').innerHTML=cs.map(c=>card(f,c,false)).join('');
  document.querySelectorAll('#all .card').forEach(e=>e.onclick=()=>{const c=f.claims.find(x=>x.id===e.dataset.id);if(c.where[0]){v.currentTime=c.where[0].startMs/1000;v.play().catch(()=>{})}});wire($('all'));now()}
v.addEventListener('loadedmetadata',()=>{if(pending!=null){v.currentTime=pending/1000;pending=null;v.play().catch(()=>{})}});
v.addEventListener('timeupdate',now);v.addEventListener('seeked',now);
$('films').innerHTML=D.films.map(f=>`<button data-url="${esc(f.edition.url)}" aria-pressed="false">${esc(f.edition.title)} · edition ${f.edition.editionNumber}</button>`).join('');
document.querySelectorAll('#films button').forEach(b=>b.onclick=()=>show(byUrl[b.dataset.url]));
function tab(c){$('tabWatch').setAttribute('aria-pressed',!c);$('tabCheck').setAttribute('aria-pressed',c);$('watchPane').hidden=c;$('checkPane').hidden=!c}
$('tabWatch').onclick=()=>tab(false);$('tabCheck').onclick=()=>tab(true);
const ans={};
function out(){$('out').value=JSON.stringify({confirmedBy:{name:$('who').value.trim(),type:'person'},at:new Date().toISOString().slice(0,10),answers:D.checks.map(k=>({n:k.n,claim:k.claim,...(ans[k.n]||{agree:null})}))},null,1)}
$('checks').innerHTML=D.checks.map(k=>`<div class="card"><span class="tag">${k.n}</span><span class="tag">${esc(k.kind)}</span>
 <p><button data-url="${esc(k.edition)}" data-ms="${k.atSeconds*1000}">Play “${esc((byUrl[k.edition]||{edition:{title:k.edition}}).edition.title)}” at ${hms(k.atSeconds*1000)}</button></p>
 <p><strong>The record expects:</strong> ${esc(k.expect)}</p><p><strong>The AI pre-check found:</strong> ${esc(k.found)} <em>(${esc(k.result)})</em></p>
 <p>${['yes','no','unsure'].map(a=>`<label><input type="radio" name="k${k.n}" value="${a}"> ${a==='yes'?'I watched it and agree':a==='no'?'I disagree':'Unsure'}</label>`).join('')}</p>
 <input type="text" data-n="${k.n}" placeholder="What you saw, if different"></div>`).join('');
wire($('checks'));
$('checks').addEventListener('input',e=>{const t=e.target;if(t.type==='radio'){const n=+t.name.slice(1);(ans[n]??={}).agree=t.value}else if(t.dataset.n){(ans[+t.dataset.n]??={agree:null}).note=t.value}out()});
$('who').addEventListener('input',out);out();
show(D.films[0]);
</script></body></html>
"""


def main(argv):
    args, media, checks, paths = argv[1:], {}, {"checks": []}, []
    while args:
        a = args.pop(0)
        if a == "--media":
            media = load_json(args.pop(0))
        elif a == "--checks":
            checks = load_json(args.pop(0))
        else:
            paths.append(a)
    if not paths:
        sys.exit(__doc__)
    statements = [load_json(p) for p in paths]
    films, limits = [], []
    for path, s in zip(paths, statements):
        errors, rep = validate(s, statements)
        if errors:
            sys.exit(f"{path} is not a valid statement; no page built:\n  " + "\n  ".join(errors))
        p = s["predicate"]
        films.append({"subject": s["subject"], "edition": p["edition"], "claims": p["claims"], "corrections": p.get("corrections", [])})
        if not rep.get("timeRangesComparedWithTheFileByAPerson"):
            limits.append(p["edition"]["title"])
    note = ""
    if limits:
        note = ("The time ranges were computed by an AI model and have not been compared with the film by a person, so a claim may "
                "appear a little before or after it is listed. No claim here has been checked by a named person.")
    data = {"films": films, "media": {k: v for k, v in media.items() if not k.startswith("_")}, "checks": checks["checks"]}
    blob = json.dumps(data, ensure_ascii=False).replace("</", "<\\/")
    sys.stdout.write(PAGE.replace("__LIMITS__", html.escape(note)).replace("__NCHECKS__", str(len(data["checks"]))).replace("__DATA__", blob))


if __name__ == "__main__":
    main(sys.argv)
