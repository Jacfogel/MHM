/* Phone ownership and explicit consent, shared by setup and account settings. */
window.MHMSms = {
  async mount(parent, onState) {
    const box = document.createElement('section');
    box.className = 'sms-connection';
    const heading = document.createElement('h3'); heading.textContent = 'SMS connection';
    const phoneLabel = document.createElement('label'); phoneLabel.textContent = 'Mobile number (including country code)';
    phoneLabel.className = 'settings-field';
    const phone = document.createElement('input'); phone.type = 'tel'; phone.autocomplete = 'tel';
    phone.inputMode = 'tel'; phone.maxLength = 40; phone.placeholder = '+1 306 555 0123';
    phone.addEventListener('blur', () => {
      const number = window.MHMPhoneInput.normalize(phone.value);
      if (number) phone.value = number;
    });
    phoneLabel.append(phone);
    const consentLabel = document.createElement('label');
    consentLabel.className = 'phone-consent';
    const consent = document.createElement('input'); consent.type = 'checkbox';
    consentLabel.append(consent, document.createTextNode(' I consent to MHM texts on this number. Message/data rates may apply. Reply STOP to opt out; START to resume.'));
    const start = document.createElement('button'); start.type = 'button'; start.textContent = 'Get connection code'; start.disabled = true;
    const verify = document.createElement('button'); verify.type = 'button'; verify.textContent = 'I sent the text — verify phone'; verify.hidden = true;
    const disconnect = document.createElement('button'); disconnect.type = 'button'; disconnect.textContent = 'Disconnect SMS'; disconnect.hidden = true;
    const status = document.createElement('p'); status.setAttribute('role', 'status');
    box.append(heading, phoneLabel, consentLabel, start, verify, disconnect, status); parent.append(box);
    const recovery = document.createElement('p'); recovery.setAttribute('role', 'status'); box.append(recovery);
    const reviewList = document.createElement('ul');
    reviewList.className = 'delivery-review-list';
    reviewList.setAttribute('aria-label', 'SMS records that need review');
    box.append(reviewList);
    for (const button of [start, verify, disconnect]) button.className = 'button button-small';
    status.className = 'form-status';
    let token = ''; let pendingPhone = ''; let pendingSender = '';
    function clearCode() {
      token = ''; pendingPhone = ''; pendingSender = ''; verify.hidden = true;
    }
    function showCode() {
      status.textContent = `From this phone, text LINK ${token} to ${pendingSender}. Then select verify. The code expires in 15 minutes.`;
      verify.hidden = false;
    }
    // A change of number needs its own consent, even if the old one is connected.
    phone.addEventListener('input', () => {
      if (pendingPhone && window.MHMPhoneInput.normalize(phone.value) === pendingPhone) return;
      consent.checked = false;
      if (token) {
        clearCode();
        status.textContent = 'The phone changed. Request a new connection code.';
      }
    });
    function setPhoneControlsAvailable(available) {
      for (const control of [phone, consent]) {
        control.disabled = !available;
        if (!control.dataset) control.dataset = {};
        control.dataset.unavailable = String(!available);
      }
    }
    setPhoneControlsAvailable(false);
    const api = async (data) => {
      const recovery = data ? 'Could not confirm the phone connection change. Keep your entries and refresh the connection to check saved state before retrying.' : 'Could not load the phone connection. Refresh the connection to try again, or choose Email or Discord.';
      const response = await fetch('/api/sms/enrollment', {
        credentials: 'same-origin', cache: 'no-store',
        ...(data ? {method: 'POST', headers: {'Content-Type': 'application/json'}, body: JSON.stringify(data)} : {}),
      }).catch(() => { throw new Error(recovery); });
      const result = await response.json().catch(() => ({}));
      if (!response.ok) throw new Error(response.status === 400 && result.error && !/^\d{3}[: ]/.test(result.error) ? result.error : recovery);
      return result;
    };
    start.addEventListener('click', async () => {
      start.disabled = true;
      status.className = 'form-status';
      try {
        const number = window.MHMPhoneInput.validate(phone);
        if (!consent.checked) throw new Error('Please confirm your consent before requesting a connection code.');
        const result = await api({action: 'start', phone: number, consent: consent.checked});
        if (window.MHMPhoneInput.normalize(phone.value) !== number || !consent.checked) {
          clearCode();
          throw new Error('Your details changed. Confirm the phone and consent, then request a new code.');
        }
        token = result.token; pendingPhone = number; pendingSender = result.sender;
        showCode();
      } catch (error) { status.className = 'form-status is-error'; status.textContent = error.message; }
      finally { start.disabled = false; }
    });
    verify.addEventListener('click', async () => {
      verify.disabled = true;
      status.className = 'form-status';
      try {
        const number = window.MHMPhoneInput.validate(phone);
        if (number !== pendingPhone) throw new Error('The phone changed. Request a new connection code.');
        if (!consent.checked) throw new Error('Please confirm your consent before connecting this phone.');
        await api({action: 'connect', phone: number, consent: consent.checked, token});
        clearCode(); disconnect.hidden = false;
        status.textContent = 'Phone connected. Choose SMS delivery and save to use it.';
        onState({connected: true, eligible: true});
      } catch (error) { status.className = 'form-status is-error'; status.textContent = error.message; }
      finally { verify.disabled = false; }
    });
    disconnect.addEventListener('click', async () => {
      disconnect.disabled = true;
      status.className = 'form-status';
      try {
        await api({action: 'disconnect'});
        clearCode(); consent.checked = false;
        status.textContent = 'SMS disconnected. Choose another delivery channel and save to resume reminders.';
        disconnect.hidden = true; onState({connected: false});
      } catch (error) { status.className = 'form-status is-error'; status.textContent = error.message; }
      finally { disconnect.disabled = false; }
    });
    async function refresh() {
      try {
        const info = await api();
        if (!phone.value) phone.value = info.phone || '';
        disconnect.hidden = !info.connected;
        setPhoneControlsAvailable(Boolean(info.available && info.eligible));
        start.disabled = !info.available || !info.eligible;
        if (!start.dataset) start.dataset = {};
        start.dataset.unavailable = String(start.disabled);
        status.className = 'form-status';
        status.textContent = !info.eligible ? 'SMS requires an active paid SMS plan. Trial accounts can use Email or Discord.'
          : !info.available ? 'SMS is not configured yet.'
          : info.connected ? 'Your verified phone is connected.' : 'Verify your phone before selecting SMS delivery.';
        if (!info.available || !info.eligible ||
            (info.connected && window.MHMPhoneInput.normalize(info.phone) === pendingPhone)) {
          clearCode();
        } else if (token && window.MHMPhoneInput.normalize(phone.value) === pendingPhone) {
          showCode();
        }
        const review = (info.delivery?.unresolved_attempts || 0) + (info.delivery?.inbound_needing_review || 0);
        recovery.textContent = info.stopped ? 'SMS is stopped. Send START from your phone to resume; reconnecting does not clear STOP.' : '';
        if (review) recovery.textContent += ` ${review} delivery or reply record(s) need review. Contact your MHM administrator before repeating a message or requested change. Provider acceptance does not confirm delivery.`;
        reviewList.textContent = '';
        const attemptLabels = {
          submitting: 'Submission was interrupted or may still be processing',
          unconfirmed: 'Submission outcome is unconfirmed',
        };
        const inboundLabels = {
          processing: 'Reply processing was interrupted or may still be processing',
          needs_review: 'Reply needs operator review',
          reply_unconfirmed: 'Reply outcome is unconfirmed',
        };
        const attemptReviews = info.delivery?.attempt_reviews || [];
        const inboundReviews = info.delivery?.inbound_reviews || [];
        for (const item of attemptReviews) {
          const row = document.createElement('li');
          row.textContent = `Submission ${item.reference}: ${attemptLabels[item.state] || 'Needs review'} (updated ${item.updated}).`;
          reviewList.append(row);
        }
        for (const item of inboundReviews) {
          const row = document.createElement('li');
          row.textContent = `Reply ${item.reference}: ${inboundLabels[item.state] || 'Needs review'} (updated ${item.updated}).`;
          reviewList.append(row);
        }
        if (info.delivery?.unresolved_attempts > attemptReviews.length ||
            info.delivery?.inbound_needing_review > inboundReviews.length) {
          const more = document.createElement('li');
          more.textContent = 'Showing the 20 most recently updated records of each type. Contact your MHM administrator for older records.';
          reviewList.append(more);
        }
        onState(info);
      } catch (error) {
        verify.hidden = true;
        recovery.textContent = '';
        reviewList.textContent = '';
        setPhoneControlsAvailable(false);
        onState({failed: true});
        if (!start.dataset) start.dataset = {};
        start.dataset.unavailable = 'true';
        start.disabled = true;
        status.className = 'form-status is-error';
        status.textContent = error.message;
      }
    }
    const retry = document.createElement('button');
    retry.type = 'button'; retry.className = 'plain-button'; retry.textContent = 'Refresh connection';
    retry.addEventListener('click', async () => { retry.disabled = true; try { await refresh(); } finally { retry.disabled = false; } });
    box.append(retry);
    await refresh();
  },
};
