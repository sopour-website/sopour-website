/* So[Pour] reservation request: 7-day window, 1 to 50 guests, 10 am to 8:30 pm seatings (winter hours) */
{
  const TZ = 'Asia/Kolkata';
  const WA = '919320831772';
  const form = document.getElementById('res-form');
  const daysEl = document.getElementById('r-days');
  const slotsEl = document.getElementById('r-slots');
  const guests = document.getElementById('r-guests');
  const $ = id => document.getElementById(id);

  // today's date in Srinagar, as Y-M-D parts
  const parts = Object.fromEntries(new Intl.DateTimeFormat('en-CA', { timeZone: TZ, year: 'numeric', month: '2-digit', day: '2-digit', hour: '2-digit', minute: '2-digit', hourCycle: 'h23' })
    .formatToParts(new Date()).map(p => [p.type, p.value]));
  const nowMin = (+parts.hour) * 60 + (+parts.minute);
  const base = new Date(Date.UTC(+parts.year, +parts.month - 1, +parts.day));
  const days = [...Array(8)].map((_, i) => new Date(base.getTime() + i * 864e5));
  const iso = d => d.toISOString().slice(0, 10);
  const fmt = (d, o) => new Intl.DateTimeFormat('en-GB', Object.assign({ timeZone: 'UTC' }, o)).format(d);

  daysEl.innerHTML = days.map((d, i) => `<label class="pill"><input type="radio" name="day" value="${iso(d)}" ${i === 0 ? '' : ''}><span><i>${i === 0 ? 'Today' : i === 1 ? 'Tomorrow' : fmt(d, { weekday: 'short' })}</i><b>${fmt(d, { day: 'numeric' })}</b><i>${fmt(d, { month: 'short' })}</i></span></label>`).join('');
  $('r-today').textContent = 'Up to 7 days ahead';

  const slotLabel = m => { const h = Math.floor(m / 60), mm = m % 60; const h12 = ((h + 11) % 12) + 1; return `${h12}:${String(mm).padStart(2, '0')} ${h < 12 ? 'am' : 'pm'}`; };
  const groups = [['Morning', 600, 690], ['Afternoon', 720, 990], ['Evening', 1020, 1230]];
  function renderSlots(dayIndex) {
    const prev = form.querySelector('input[name=slot]:checked');
    const keep = prev ? prev.value : null;
    slotsEl.innerHTML = groups.map(([name, from, to]) => {
      let pills = '';
      for (let m = from; m <= to; m += 30) {
        const past = dayIndex === 0 && m < nowMin + 60;
        pills += `<label class="pill"><input type="radio" name="slot" value="${m}" ${past ? 'disabled' : ''} ${String(m) === keep && !past ? 'checked' : ''}><span>${slotLabel(m)}</span></label>`;
      }
      return `<div class="slot-g"><div class="k">${name}</div><div class="pills" role="radiogroup" aria-label="${name}">${pills}</div></div>`;
    }).join('');
    if (dayIndex === 0 && !slotsEl.querySelector('input:not(:disabled)')) {
      slotsEl.insertAdjacentHTML('afterbegin', '<p class="note" style="margin:0 0 16px">Today is fully past its last seating. Tomorrow is open.</p>');
    }
  }

  function dayIndex() { const c = form.querySelector('input[name=day]:checked'); return c ? days.findIndex(d => iso(d) === c.value) : -1; }
  // default: today if seatings remain, else tomorrow
  const startDay = nowMin + 60 <= 1320 ? 0 : 1;
  daysEl.querySelectorAll('input')[startDay].checked = true;
  renderSlots(startDay);

  function summary() {
    const di = dayIndex();
    const slot = form.querySelector('input[name=slot]:checked');
    $('s-date').textContent = di >= 0 ? fmt(days[di], { weekday: 'long', day: 'numeric', month: 'long' }) : 'Choose a day';
    $('s-time').textContent = slot ? slotLabel(+slot.value) : 'Choose a time';
    $('s-guests').textContent = guests.value + (+guests.value === 1 ? ' guest' : ' guests');
    $('s-seat').textContent = form.querySelector('input[name=seating]:checked').value;
  }
  form.addEventListener('change', e => {
    if (e.target.name === 'day') renderSlots(dayIndex());
    summary();
  });
  document.querySelectorAll('[data-g]').forEach(b => b.addEventListener('click', () => {
    guests.value = Math.min(50, Math.max(1, (+guests.value || 1) + (+b.dataset.g)));
    summary();
  }));
  guests.addEventListener('input', () => { if (+guests.value > 50) guests.value = 50; summary(); });
  guests.addEventListener('blur', () => { guests.value = Math.min(50, Math.max(1, +guests.value || 1)); summary(); });
  summary();

  const err = (id, msg) => { $(id).textContent = msg || ''; };
  form.addEventListener('submit', async e => {
    e.preventDefault();
    if (form.company.value) return;
    const name = $('r-name').value.trim();
    const phone = $('r-phone').value.replace(/[^\d+]/g, '');
    const email = $('r-email').value.trim();
    const slot = form.querySelector('input[name=slot]:checked');
    let ok = true;
    err('e-time', slot ? '' : 'Choose a time for your table.'); if (!slot) ok = false;
    err('e-name', name ? '' : 'Your name, please.'); if (!name) ok = false;
    const digits = phone.replace(/\D/g, '');
    const phoneOk = digits.length >= 10 && digits.length <= 13;
    err('e-phone', phoneOk ? '' : 'A 10 digit mobile number, please.'); if (!phoneOk) ok = false;
    const emailOk = !email || /^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(email);
    err('e-email', emailOk ? '' : 'That email looks incomplete.'); if (!emailOk) ok = false;
    if (!ok) { const first = form.querySelector('.err:not(:empty)'); if (first) first.closest('.step').scrollIntoView({ behavior: 'smooth', block: 'center' }); return; }

    const di = dayIndex();
    $('r-date-v').value = fmt(days[di], { weekday: 'long', day: 'numeric', month: 'long', year: 'numeric' });
    $('r-time-v').value = slotLabel(+slot.value);
    const btn = document.querySelector('button[form="res-form"]');
    if (btn) { btn.disabled = true; btn.dataset.label = btn.textContent; btn.textContent = 'Sending...'; }
    const sent = await SP.netlifyPost(form);
    if (btn) { btn.disabled = false; btn.textContent = btn.dataset.label; }
    if (sent) SP.track('reservation_request', { guests: +guests.value, value: 1, currency: 'INR' });

    const occ = form.querySelector('input[name=occasion]:checked').value;
    const lines = [
      'Hello So[Pour], I would like to request a table.',
      `Date: ${$('r-date-v').value}`,
      `Time: ${$('r-time-v').value}`,
      `Guests: ${guests.value}`,
      `Seating: ${form.querySelector('input[name=seating]:checked').value}`,
      `Name: ${name}`,
      `Mobile: ${phone}`
    ];
    if (email) lines.push(`Email: ${email}`);
    if (occ !== 'Just because') lines.push(`Occasion: ${occ}`);
    if ($('r-bday').value) lines.push(`Birthday: ${$('r-bday').value}`);
    if ($('r-anniv').value) lines.push(`Anniversary: ${$('r-anniv').value}`);
    if ($('r-note').value.trim()) lines.push(`Note: ${$('r-note').value.trim()}`);
    $('r-wa').href = `https://wa.me/${WA}?text=${encodeURIComponent(lines.join('\n'))}`;
    const when = `${$('r-date-v').value}, ${$('r-time-v').value}, ${guests.value} ${+guests.value === 1 ? 'guest' : 'guests'}.`;
    if (sent) {
      $('r-done-lbl').textContent = 'Request received';
      $('r-done-h').innerHTML = 'We have your <em>request.</em>';
      $('r-done-text').textContent = `${when} We will confirm your table shortly on WhatsApp or by phone.`;
      $('r-home').style.display = ''; $('r-wa').textContent = 'Also send on WhatsApp'; $('r-wa').classList.remove('solid');
      $('r-done-small').hidden = false;
    } else {
      // the request did not reach us: WhatsApp becomes the way to send it
      $('r-done-lbl').textContent = 'Not sent yet';
      $('r-done-h').innerHTML = 'Please send it on <em>WhatsApp.</em>';
      $('r-done-text').textContent = `${when} Our form could not be reached just now, so your request has not been sent. Tap below to send it to us on WhatsApp.`;
      $('r-home').style.display = 'none'; $('r-wa').textContent = 'Send on WhatsApp'; $('r-wa').classList.add('solid');
      $('r-done-small').hidden = true;
    }
    $('r-sum').style.display = 'none';
    $('r-done').classList.add('show');
    $('r-done').scrollIntoView({ behavior: 'smooth', block: 'center' });
    $('r-done').focus({ preventScroll: true });
  });
}
