(() => {
  const toggle = document.getElementById('conversation-memory-enabled');
  const status = document.getElementById('conversation-memory-status');
  const list = document.getElementById('conversation-memory-list');
  const clearButton = document.getElementById('clear-conversation-memory');
  if (!toggle || !status || !list || !clearButton) return;

  const pageSize = 25;
  let revision = '';
  let total = 0;
  let offset = 0;
  let busy = false;

  function setStatus(message, failed = false) {
    status.textContent = message;
    status.classList.toggle('is-error', failed);
  }

  async function request(method = 'GET', payload = null, pageOffset = 0) {
    const url = new URL('/api/privacy/memory', location.origin);
    if (method === 'GET') {
      url.searchParams.set('offset', String(pageOffset));
      url.searchParams.set('limit', String(pageSize));
    }
    const response = await fetch(url, {
      method,
      credentials: 'same-origin',
      cache: 'no-store',
      headers: payload ? { 'Content-Type': 'application/json' } : {},
      ...(payload ? { body: JSON.stringify(payload) } : {}),
    }).catch(() => { throw new Error('MHM could not reach your privacy settings. Check your connection, then reload this page.'); });
    const result = await response.json().catch(() => ({}));
    if (response.status === 401) {
      window.dispatchEvent(new Event('mhm:signed-out'));
      location.replace('login.html');
      throw new Error('Please sign in again to manage saved conversation history.');
    }
    if (!response.ok) throw new Error(result.error || 'MHM could not confirm that change. Reload the history before trying again.');
    return result;
  }

  function dateLabel(value) {
    const date = new Date(value);
    return Number.isNaN(date.getTime()) ? 'Saved conversation' : date.toLocaleString();
  }

  function renderPage(data) {
    revision = data.revision;
    total = data.total;
    offset = data.offset;
    toggle.checked = data.enabled;
    toggle.disabled = false;
    clearButton.disabled = busy || total === 0;
    list.replaceChildren();
    if (!data.enabled) {
      setStatus('Conversation saving is off. Saved conversation history has been cleared.');
      return;
    }
    if (!total) {
      setStatus('No saved conversation history.');
      return;
    }
    setStatus(`Showing ${offset + 1}–${Math.min(offset + data.items.length, total)} of ${total} saved exchanges.`);

    for (const item of data.items) {
      const article = document.createElement('article');
      article.className = 'card memory-entry';
      const heading = document.createElement('h5');
      heading.textContent = dateLabel(item.timestamp);
      const userLabel = document.createElement('label');
      userLabel.textContent = 'You said';
      const userText = document.createElement('textarea');
      userText.value = item.user_message || '';
      userText.maxLength = 2000;
      userText.rows = 3;
      userLabel.append(userText);
      const replyLabel = document.createElement('label');
      replyLabel.textContent = 'MHM replied';
      const replyText = document.createElement('textarea');
      replyText.value = item.ai_response || '';
      replyText.maxLength = 4000;
      replyText.rows = 4;
      replyLabel.append(replyText);
      const actions = document.createElement('div');
      actions.className = 'memory-actions';
      const save = document.createElement('button');
      save.className = 'button';
      save.type = 'button';
      save.textContent = 'Save correction';
      const remove = document.createElement('button');
      remove.className = 'plain-button danger-button';
      remove.type = 'button';
      remove.textContent = 'Delete exchange';
      save.addEventListener('click', () => mutate({
        action: 'edit',
        revision,
        interaction_id: item.interaction_id,
        user_message: userText.value,
        ai_response: replyText.value,
      }, offset));
      remove.addEventListener('click', () => {
        if (window.confirm('Delete this saved conversation exchange?')) {
          mutate({ action: 'delete', revision, interaction_id: item.interaction_id }, offset);
        }
      });
      actions.append(save, remove);
      article.append(heading, userLabel, replyLabel, actions);
      list.append(article);
    }

    if (total > pageSize) {
      const pagination = document.createElement('div');
      pagination.className = 'memory-actions';
      const previous = document.createElement('button');
      previous.className = 'plain-button';
      previous.type = 'button';
      previous.textContent = 'Newer exchanges';
      previous.disabled = offset === 0 || busy;
      previous.addEventListener('click', () => load(Math.max(0, offset - pageSize)));
      const next = document.createElement('button');
      next.className = 'plain-button';
      next.type = 'button';
      next.textContent = 'Older exchanges';
      next.disabled = offset + pageSize >= total || busy;
      next.addEventListener('click', () => load(offset + pageSize));
      pagination.append(previous, next);
      list.append(pagination);
    }
  }

  async function load(pageOffset = 0) {
    try {
      toggle.disabled = true;
      const data = await request('GET', null, pageOffset);
      if (!data.items.length && data.total > 0 && pageOffset >= data.total) {
        await load(Math.max(0, Math.floor((data.total - 1) / pageSize) * pageSize));
        return;
      }
      renderPage(data);
    } catch (error) {
      setStatus(error.message, true);
    } finally {
      toggle.disabled = busy;
    }
  }

  async function mutate(payload, pageOffset = 0) {
    if (busy) return;
    busy = true;
    toggle.disabled = true;
    clearButton.disabled = true;
    setStatus('Saving your privacy change.');
    try {
      await request('POST', payload);
      await load(Math.min(pageOffset, Math.max(0, total - 1)));
    } catch (error) {
      setStatus(error.message, true);
      await load(pageOffset);
    } finally {
      busy = false;
      toggle.disabled = false;
      clearButton.disabled = total === 0;
    }
  }

  toggle.addEventListener('change', () => {
    const enabled = toggle.checked;
    if (!enabled && !window.confirm('Turn off conversation saving and delete all saved chat exchanges? This cannot be undone.')) {
      toggle.checked = true;
      return;
    }
    mutate({ action: 'set_enabled', enabled, revision });
  });

  clearButton.addEventListener('click', () => {
    if (window.confirm('Permanently clear all saved conversation history?')) {
      mutate({ action: 'clear', revision });
    }
  });

  load();
})();
