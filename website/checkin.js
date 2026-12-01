(() => {
  const status = document.getElementById('checkin-status');
  const panel = document.getElementById('checkin-panel');
  const progress = document.getElementById('checkin-progress');
  const progressBar = document.getElementById('checkin-progress-bar');
  const choiceHint = document.getElementById('checkin-choice-hint');
  const message = document.getElementById('checkin-message');
  const off = document.getElementById('checkin-off');
  const form = document.getElementById('checkin-form');
  const choices = document.getElementById('checkin-choices');
  const sleepPanel = document.getElementById('checkin-sleep');
  const sleepChunks = document.getElementById('checkin-sleep-chunks');
  const sleepAdd = document.getElementById('checkin-sleep-add');
  const answerField = document.getElementById('checkin-answer-field');
  const answer = document.getElementById('checkin-answer');
  const save = document.getElementById('checkin-save');
  let sending = false;

  function showStatus(text, error = false) {
    status.textContent = text;
    status.classList.toggle('is-error', error);
  }

  function setBusy(busy) {
    sending = busy;
    if (busy) form.setAttribute('aria-busy', 'true');
    else form.removeAttribute('aria-busy');
    for (const control of form.querySelectorAll('button, input, select')) control.disabled = busy;
  }

  async function api(path, method = 'GET', payload) {
    const recoveryMessage = method === 'GET' ? 'MHM could not load check-in status. This request did not change recorded check-ins. Check your connection, then reload.' : 'MHM could not confirm that the check-in action finished. Your latest answer may already be saved. Keep a copy of your answer, then reload to check the current question or completion before answering again.';
    const response = await fetch(path, {
      method,
      credentials: 'same-origin',
      cache: 'no-store',
      ...(payload === undefined ? {} : {
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify(payload),
      }),
    }).catch(() => { throw new Error(recoveryMessage); });
    const result = await response.json().catch(() => ({}));
    if (response.status === 401) {
      window.dispatchEvent(new Event('mhm:signed-out'));
      location.replace('login.html');
      throw new Error('Please log in again.');
    }
    if (!response.ok) throw new Error((result.error && !result.error.startsWith('MHM could not confirm that this request finished.') && !result.error.startsWith('MHM could not load this view.') ? result.error : recoveryMessage));
    return result;
  }

  function show(result) {
    panel.hidden = false;
    message.textContent = result.enabled === false
      ? ''
      : (result.message || (result.active ? '' : 'When you are ready, start a short check-in.'));
    progress.textContent = result.active && result.index && result.total ? `Question ${result.index} of ${result.total}` : '';
    // Count answered/skipped questions, not the question still on screen.
    const hasProgress = result.active && Number.isInteger(result.index) && Number.isInteger(result.total) && result.total > 0 && result.index >= 1 && result.index <= result.total;
    progressBar.hidden = !hasProgress;
    progressBar.max = hasProgress ? result.total : 1;
    progressBar.value = hasProgress ? result.index - 1 : 0;
    off.hidden = result.enabled !== false;
    form.hidden = !result.active;
    answer.value = '';
    renderChoices(result);
    showStatus('');
  }

  function choiceButton(label, value, level = null) {
    const button = document.createElement('button');
    button.type = 'button';
    button.className = 'checkin-choice';
    button.setAttribute('aria-label', level === null ? label : `${value} of 5: ${label}`);
    if (level !== null) {
      // Neutral bars express magnitude without implying high scores are healthier.
      const meter = document.createElement('span');
      meter.className = 'checkin-choice-meter';
      meter.setAttribute('aria-hidden', 'true');
      for (let segment = 1; segment <= 5; segment += 1) {
        const bar = document.createElement('span');
        bar.className = segment <= level ? 'checkin-meter-segment is-filled' : 'checkin-meter-segment';
        meter.appendChild(bar);
      }
      const number = document.createElement('span');
      number.className = 'checkin-choice-number';
      number.textContent = value;
      button.append(meter, number);
    }
    const caption = document.createElement('span');
    caption.className = 'checkin-choice-label';
    caption.textContent = label;
    button.appendChild(caption);
    button.addEventListener('click', () => send({ action: 'answer', answer: value }));
    return button;
  }

  function timeSelect(values, selected) {
    const select = document.createElement('select');
    for (const value of values) {
      const option = document.createElement('option');
      option.value = value;
      option.textContent = value;
      option.selected = value === selected;
      select.appendChild(option);
    }
    return select;
  }

  function sleepTime(label, hour, minute, meridiem) {
    const field = document.createElement('label');
    field.textContent = label;
    const times = document.createElement('span');
    times.className = 'checkin-sleep-times';
    times.append(
      timeSelect(['1', '2', '3', '4', '5', '6', '7', '8', '9', '10', '11', '12'], hour),
      timeSelect(['00', '15', '30', '45'], minute),
      timeSelect(['AM', 'PM'], meridiem),
    );
    field.appendChild(times);
    return field;
  }

  function sleepRow(removable) {
    const row = document.createElement('div');
    row.className = 'checkin-sleep-row';
    row.append(sleepTime('Fell asleep', '11', '00', 'PM'), sleepTime('Woke up', '7', '00', 'AM'));
    if (removable) {
      const remove = document.createElement('button');
      remove.type = 'button';
      remove.className = 'plain-button';
      remove.textContent = 'Remove';
      remove.addEventListener('click', () => {
        row.remove();
        refreshSleepAdd();
      });
      row.appendChild(remove);
    }
    return row;
  }

  function refreshSleepAdd() {
    sleepAdd.hidden = sleepChunks.childElementCount >= 3;
  }

  function renderSleep() {
    sleepChunks.replaceChildren(sleepRow(false));
    refreshSleepAdd();
  }

  function sleepAnswer() {
    return [...sleepChunks.querySelectorAll('.checkin-sleep-row')].map(row => {
      const [hour, minute, meridiem, wakeHour, wakeMinute, wakeMeridiem] = [...row.querySelectorAll('select')].map(select => select.value);
      return `${hour}:${minute} ${meridiem}-${wakeHour}:${wakeMinute} ${wakeMeridiem}`;
    }).join('; ');
  }

  function renderChoices(result) {
    choices.replaceChildren();
    const type = result.active ? result.question_type : null;
    const sleep = type === 'time_pair';
    const typed = type !== 'scale_1_5' && type !== 'yes_no' && !sleep;
    if (type === 'scale_1_5') {
      const labels = ['Lowest', 'Low', 'Middle', 'High', 'Highest'];
      for (let number = 1; number <= 5; number += 1) choices.appendChild(choiceButton(labels[number - 1], String(number), number));
    } else if (type === 'yes_no') {
      choices.appendChild(choiceButton('Yes', 'yes'));
      choices.appendChild(choiceButton('No', 'no'));
    }
    if (type === 'optional_text') answer.placeholder = 'A short note';
    else answer.placeholder = 'A number, yes or no, or a short note';
    if (sleep) renderSleep();
    sleepPanel.hidden = !sleep;
    answerField.hidden = !typed;
    save.hidden = type === 'scale_1_5' || type === 'yes_no';
    answer.required = typed;
    choices.hidden = choices.childElementCount === 0;
    choiceHint.hidden = choices.hidden;
  }

  async function send(payload) {
    if (sending) return;
    setBusy(true);
    showStatus(payload.action === 'start' ? 'Starting your check-in…' : 'Saving…');
    try {
      show(await api('/api/checkins', 'POST', payload));
      if (!form.hidden) message.focus();
    } catch (error) {
      showStatus(error.message, true);
    } finally {
      setBusy(false);
      if (!form.hidden && !answerField.hidden) answer.focus();
    }
  }

  form.addEventListener('submit', event => {
    event.preventDefault();
    send({ action: 'answer', answer: sleepPanel.hidden ? answer.value.trim() : sleepAnswer() });
  });
  sleepAdd.addEventListener('click', () => {
    if (sleepChunks.childElementCount >= 3) return;
    sleepChunks.appendChild(sleepRow(true));
    refreshSleepAdd();
  });
  document.getElementById('checkin-skip').addEventListener('click', () => send({ action: 'skip' }));
  document.getElementById('checkin-cancel').addEventListener('click', () => {
    if (window.confirm('Cancel this check-in? Answers so far will not be saved.')) send({ action: 'cancel' });
  });

  api('/api/checkins').then(async result => {
    if (result.enabled !== false && !result.active && !result.completed_today) {
      showStatus('Starting your check-in…');
      result = await api('/api/checkins', 'POST', { action: 'start' });
    }
    show(result);
  }).catch(error => {
    panel.hidden = true;
    showStatus(error.message, true);
  });
})();
