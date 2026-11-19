'use strict';
let current = null;
const el = id => document.getElementById(id);
function node(tag, text) { const n = document.createElement(tag); n.textContent = text; return n; }
function mailList() {
  const recipient = el('recipient').value;
  el('messages').replaceChildren();
  for (const record of current.messages.filter(r => !recipient || r.data.to === recipient)) {
    const m = record.data;
    const receipt = record.receipt_kind || (m.ack ? 'ACK_RECORDED_NOT_ACCEPTANCE' : 'NO_ACK_RECORDED');
    const b = node('button', `${receipt.replaceAll('_', ' ')} | ${m.sender} → ${m.to}\n${m.subject}`);
    b.type = 'button';
    b.onclick = async () => {
      try {
        const response = await fetch('/api/messages/' + encodeURIComponent(m.id));
        if (!response.ok) throw new Error('Message unavailable: ' + response.status);
        el('mailDetail').textContent = JSON.stringify(await response.json(), null, 2);
      } catch (e) { el('mailDetail').textContent = String(e); }
    };
    el('messages').append(b);
  }
}
async function refresh() {
  try {
    const response = await fetch('/api/fleet', {cache:'no-store'});
    if (!response.ok) throw new Error('Snapshot unavailable: ' + response.status);
    current = await response.json();
    const observed = Date.parse(current.observed_at || '');
    const age = Number.isFinite(observed) ? Math.max(0, Math.floor((Date.now()-observed)/1000)) : null;
    el('health').textContent = `${current.health} | Git observation ${current.observed_at || 'pending'}${age === null ? '' : ' | age ' + age + 's'} | Migration ${current.migration} | Backend polls Git every 120 seconds; this page refreshes every 30 seconds. Runtime presence UNKNOWN.`;
    el('provenance').textContent = JSON.stringify({refs:current.refs, errors:current.errors, scope:current.scope},null,2);
    const counts = {};
    for (const {data:s} of current.stories) counts[s.state] = (counts[s.state] || 0)+1;
    el('stats').replaceChildren();
    for (const key of ['PROPOSED','READY','IN_PROGRESS','RESULT_SUBMITTED','ACCEPTED','CLOSED']) {
      const div = node('div',''); div.className='stat'; div.append(node('strong',String(counts[key] || 0)),node('span',key)); el('stats').append(div);
    }
    el('agents').replaceChildren();
    for (const actor of current.roster) {
      const div=node('article','');div.className='agent';div.append(node('b',actor),node('small','Actual model/process availability: UNKNOWN'));
      const tasks=current.stories.filter(r=>r.data.assignee===actor).map(r=>`${r.data.id}: ${r.data.state}`);
      div.append(node('p',tasks.join(' · ') || 'No recorded story assignment. Not proof of idleness.'));
      div.append(node('small',`No non-automated ACK recorded in displayed mail: ${current.messages.filter(r=>r.data.to===actor&&(!r.data.ack||r.receipt_kind==='AUTOMATED_TRANSPORT_ONLY')).length}`)); el('agents').append(div);
    }
    el('stories').replaceChildren();
    for (const record of current.stories) {
      const s=record.data, tr=node('tr',''), td=node('td',''), b=node('button',s.id); b.type='button';
      b.onclick=()=>{el('storyDetail').textContent=JSON.stringify(record,null,2);};td.append(b);tr.append(td,node('td',s.title),node('td',s.state),node('td',s.assignee || 'Unassigned'));el('stories').append(tr);
    }
    const selected=el('recipient').value;
    el('recipient').replaceChildren(node('option','All recipients'));el('recipient').firstChild.value='';
    for (const actor of [...new Set([...current.roster,...current.messages.map(r=>r.data.to)])]) {const o=node('option',actor);o.value=actor;el('recipient').append(o);}
    el('recipient').value=selected;
    el('mailScope').textContent=`Latest ${current.messages.length} of ${current.total_messages || 0} fetched messages shown. ACK is not approval or work completion. Known daemon auto-ACKs are transport-only, not proof of worker read/acceptance.`;
    mailList();
  } catch(e) { el('health').textContent='DISPLAY REFRESH FAILED: '+String(e)+'. Any displayed data may be stale; do not infer active work.'; }
}
el('refresh').onclick=refresh;el('recipient').onchange=mailList;refresh();setInterval(refresh,30000);
