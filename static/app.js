'use strict';
const $=id=>document.getElementById(id);
let nextId=0;
const escapeHtml=value=>String(value??'').replace(/[&<>"']/g,ch=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[ch]));
function newItem(item={}){
 const index=nextId++;
 const wrap=document.createElement('div');wrap.className='item';wrap.dataset.itemId=String(index);
 wrap.innerHTML=`<div class="item-head"><strong>Inspection item</strong><button type="button" data-action="remove" aria-label="Remove this item">Remove</button></div>
 <div class="item-row"><div><label>Room<input data-key="room" maxlength="80" required value="${escapeHtml(item.room||'Bedroom')}"></label></div><div><label>Item<input data-key="name" maxlength="80" required value="${escapeHtml(item.name||'Wall')}"></label></div></div>
 <label>Condition<select data-key="condition"><option value="">Not selected</option>${['Good','Damaged','Unsure'].map(v=>`<option value="${v}" ${item.condition===v?'selected':''}>${v}</option>`).join('')}</select></label>
 <div class="checks"><label><input type="checkbox" data-key="has_photo" ${item.has_photo?'checked':''}> Photo attached</label><label><input type="checkbox" data-key="has_video" ${item.has_video?'checked':''}> Video attached</label><label><input type="checkbox" data-key="missing_evidence_acknowledged" ${item.missing_evidence_acknowledged?'checked':''}> I acknowledge missing photo/video</label></div>
 <label>Notes (optional)<input data-key="notes" maxlength="1000" value="${escapeHtml(item.notes||'')}"></label>`;
 wrap.querySelector('[data-action="remove"]').addEventListener('click',()=>wrap.remove());
 $('items').appendChild(wrap);
}
function payload(){
 return {property_name:$('property').value.trim(),inspection_type:$('type').value,items:[...$('items').children].map(el=>({
 room:el.querySelector('[data-key="room"]').value.trim(),
 name:el.querySelector('[data-key="name"]').value.trim(),
 condition:el.querySelector('[data-key="condition"]').value||null,
 has_photo:el.querySelector('[data-key="has_photo"]').checked,
 has_video:el.querySelector('[data-key="has_video"]').checked,
 missing_evidence_acknowledged:el.querySelector('[data-key="missing_evidence_acknowledged"]').checked,
 notes:el.querySelector('[data-key="notes"]').value
 }))};
}
async function loadExample(){
 try{
  const r=await fetch('/api/sample');if(!r.ok)throw new Error(`HTTP ${r.status}`);
  const d=await r.json();$('property').value=d.property_name;$('type').value=d.inspection_type;$('items').replaceChildren();d.items.forEach(newItem);
  $('connection').textContent='API connected · Sample loaded from GET /api/sample';
 }catch(e){$('connection').textContent='API connection failed: '+e.message;}
}
async function validate(){
 $('result').innerHTML='<div class="empty">Sending POST /api/validate-inspection…</div>';
 try{
  const r=await fetch('/api/validate-inspection',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify(payload())});
  const d=await r.json();
  if(!r.ok){$('result').innerHTML=`<div class="issue">Validation error (HTTP ${r.status}). Check that a property and at least one valid item are present.<pre>${escapeHtml(JSON.stringify(d,null,2))}</pre></div>`;return;}
  const issues=d.items.filter(x=>!x.ready);
  $('result').innerHTML=`<div class="badge ${d.can_finish?'good':'bad'}">${escapeHtml(d.status)}</div><div class="stat"><div><b>${d.total_items}</b><small>Items</small></div><div><b>${d.recorded_conditions}</b><small>Recorded</small></div><div><b>${issues.length}</b><small>Needs attention</small></div></div>${issues.length?issues.map(x=>`<div class="issue"><strong>${escapeHtml(x.room)} · ${escapeHtml(x.item)}</strong>${x.issues.map(escapeHtml).join(' · ')}</div>`).join(''):'<div class="empty">All selected items meet the validation requirements.</div>'}<p class="hint">Server data stored: ${d.saved_to_server?'Yes':'No'} · Status ${r.status}</p>`;
 }catch(e){$('result').innerHTML=`<div class="issue">Unable to reach FastAPI server: ${escapeHtml(e.message)}</div>`;}
}
$('add-item').addEventListener('click',()=>newItem());
$('validate').addEventListener('click',validate);
$('load-example').addEventListener('click',loadExample);
loadExample();
