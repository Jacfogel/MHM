(() => {
  const status = document.getElementById('checkin-status');
  const panel = document.getElementById('checkin-panel');
  const progress = document.getElementById('checkin-progress');
  const progressBar = document.getElementById('checkin-progress-bar');
  const message = document.getElementById('checkin-message');
  const off = document.getElementById('checkin-off');
  const form = document.getElementById('checkin-form');
  const questions = document.getElementById('checkin-questions');
  const fields = new Map();
  form.hidden = true;
  let snapshot;
  let sending = false;

  function showStatus(text, error = false) {
    status.textContent = text;
    status.classList.toggle('is-error', error);
  }

  function setBusy(busy) {
    sending = busy;
    if (busy) form.setAttribute('aria-busy', 'true');
    else form.removeAttribute('aria-busy');
    for (const control of form.querySelectorAll('button, input, select, textarea')) control.disabled = busy;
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

  function sleepRow(removable, refresh) {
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
        refresh();
      });
      row.appendChild(remove);
    }
    return row;
  }


  function updateProgress() {
    const answered = [...fields.values()].filter(field => field.read().trim()).length;
    progress.textContent = `${answered} of ${fields.size} answered here. Blank answers will be skipped.`;
    progressBar.max = Math.max(fields.size, 1);
    progressBar.value = answered;
    progressBar.hidden = fields.size === 0;
  }

  function choiceButton(label, value, level, choose) {
    const button = document.createElement('button');
    button.type = 'button';
    button.className = 'checkin-choice';
    button.setAttribute('aria-pressed', 'false');
    button.setAttribute('aria-label', level === null ? label : `${value} of 5: ${label}`);
    if (level !== null) {
      // Magnitude is neutral: a high symptom score does not mean better health.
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
    button.addEventListener('click', () => { if (!sending) choose(value); });
    return button;
  }

  function renderQuestion(question, index) {
    const section = document.createElement('fieldset');
    section.className = 'checkin-question-card';
    const legend = document.createElement('legend');
    legend.textContent = question.text;
    section.appendChild(legend);
    let read;
    let clear;
    if (question.type === 'scale_1_5' || question.type === 'yes_no') {
      const group = document.createElement('div');
      group.className = 'checkin-choices';
      let selected = '';
      const buttons = [];
      const choose = value => {
        selected = value;
        for (const [button, answer] of buttons) button.setAttribute('aria-pressed', String(answer === selected));
        updateProgress();
      };
      const labels = ['Lowest', 'Low', 'Middle', 'High', 'Highest'];
      const options = question.type === 'scale_1_5'
        ? labels.map((label, i) => [label, String(i + 1), i + 1])
        : [['Yes', 'yes', null], ['No', 'no', null]];
      for (const [label, value, level] of options) {
        const button = choiceButton(label, value, level, choose);
        buttons.push([button, value]);
        group.appendChild(button);
      }
      section.appendChild(group);
      read = () => selected;
      clear = () => choose('');
    } else if (question.type === 'time_pair') {
      const chunks = document.createElement('div');
      chunks.className = 'checkin-sleep';
      const add = document.createElement('button');
      add.type = 'button';
      add.className = 'plain-button';
      add.textContent = 'Add a sleep period';
      const refresh = () => { add.hidden = chunks.childElementCount >= 3; updateProgress(); };
      add.addEventListener('click', () => {
        if (sending || chunks.childElementCount >= 3) return;
        chunks.appendChild(sleepRow(true, refresh));
        refresh();
      });
      section.append(chunks, add);
      // No default sleep answer: adding a period is an explicit user choice.
      read = () => [...chunks.querySelectorAll('.checkin-sleep-row')].map(row => {
        const [h, m, a, wh, wm, wa] = [...row.querySelectorAll('select')].map(select => select.value);
        return `${h}:${m} ${a}-${wh}:${wm} ${wa}`;
      }).join('; ');
      clear = () => { chunks.replaceChildren(); refresh(); };
    } else {
      const input = document.createElement(question.type === 'optional_text' ? 'textarea' : 'input');
      input.id = `checkin-answer-${index}`;
      input.maxLength = 2000;
      input.className = 'checkin-text-answer';
      input.setAttribute('aria-label', question.text);
      input.placeholder = question.type === 'optional_text' ? 'A short note (optional)' : 'Your answer (optional)';
      input.addEventListener('input', updateProgress);
      section.appendChild(input);
      read = () => input.value.trim();
      clear = () => { input.value = ''; updateProgress(); };
    }
    const skip = document.createElement('button');
    skip.type = 'button';
    skip.className = 'plain-button';
    skip.textContent = 'Clear / skip';
    skip.addEventListener('click', () => { if (!sending) clear(); });
    section.appendChild(skip);
    fields.set(question.key, { read });
    questions.appendChild(section);
  }

  function renderForm(result) {
    snapshot = result;
    fields.clear();
    questions.replaceChildren();
    result.questions.forEach(renderQuestion);
    message.textContent = result.answered
      ? `${result.answered} earlier question(s) already answered. Finish the remaining questions below.`
      : 'Answer at your own pace. You can change your choices before saving.';
    form.hidden = false;
    updateProgress();
  }

  form.addEventListener('submit', async event => {
    event.preventDefault();
    if (sending || !snapshot) return;
    const answers = Object.fromEntries([...fields].map(([key, field]) => [key, field.read() || null]));
    if (Object.values(answers).every(value => value === null) && !window.confirm('Save this check-in with all remaining questions skipped?')) return;
    setBusy(true);
    showStatus('Saving your check-in.');
    try {
      const result = await api('/api/checkins/form', 'POST', { revision: snapshot.revision, answers });
      if (!result.completed) throw new Error('MHM could not confirm your check-in was saved. Keep a copy of your answers, then reload to check.');
      form.hidden = true;
      progressBar.hidden = true;
      progress.textContent = '';
      message.textContent = result.message || 'Thanks for checking in.';
      message.focus();
      showStatus('Check-in saved.');
    } catch (error) {
      // Keep every draft visible after validation or unconfirmed-save failures.
      showStatus(error.message, true);
    } finally {
      setBusy(false);
    }
  });

  document.getElementById('checkin-cancel').addEventListener('click', async () => {
    if (sending || !window.confirm('Cancel this check-in? Your answers on this page will not be saved.')) return;
    setBusy(true);
    try {
      const result = await api('/api/checkins', 'POST', { action: 'cancel' });
      form.hidden = true;
      progressBar.hidden = true;
      progress.textContent = '';
      message.textContent = result.message;
      showStatus('');
    } catch (error) { showStatus(error.message, true); }
    finally { setBusy(false); }
  });

  async function load() {
    let result = await api('/api/checkins');
    if (result.enabled !== false && !result.active && !result.completed_today) {
      result = await api('/api/checkins', 'POST', { action: 'start' });
    }
    panel.hidden = false;
    off.hidden = result.enabled !== false;
    form.hidden = true;
    if (result.enabled !== false && result.active) renderForm(await api('/api/checkins/form'));
    else message.textContent = result.enabled === false ? '' : (result.message || 'Your check-in is complete.');
    showStatus('');
  }
  load().catch(error => { showStatus(error.message, true); });
})();
