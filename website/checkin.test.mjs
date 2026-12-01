import assert from 'node:assert/strict';
import { readFile } from 'node:fs/promises';
import test from 'node:test';
import vm from 'node:vm';
const source = await readFile(new URL('./checkin.js', import.meta.url), 'utf8');
function element(tagName = 'div') {
  const classes = new Set();
  return {
    tagName: tagName.toUpperCase(),
    hidden: false,
    disabled: false,
    textContent: '',
    value: '',
    childNodes: [],
    attributes: {},
    listeners: {},
    classList: {
      toggle(name, force) {
        if (force === undefined ? !classes.has(name) : force) classes.add(name);
        else classes.delete(name);
      },
      contains(name) { return classes.has(name); },
    },
    get childElementCount() { return this.childNodes.length; },
    setAttribute(name, value) { this.attributes[name] = value; },
    removeAttribute(name) { delete this.attributes[name]; },
    addEventListener(type, listener) { this.listeners[type] = listener; },
    appendChild(child) {
      child.parent = this;
      this.childNodes.push(child);
      if (this.tagName === 'SELECT' && child.selected) this.value = child.value;
      return child;
    },
    append(...children) { for (const child of children) this.appendChild(child); },
    replaceChildren(...children) { this.childNodes = children; },
    querySelectorAll(selector) {
      const descendants = [];
      const visit = child => {
        if (selector === 'select' && child.tagName === 'SELECT') descendants.push(child);
        if (selector === '.checkin-sleep-row' && child.className === 'checkin-sleep-row') descendants.push(child);
        for (const grandchild of child.childNodes || []) visit(grandchild);
      };
      for (const child of this.childNodes) visit(child);
      return descendants;
    },
    focus() { this.focused = true; },
    remove() { this.parent.childNodes = this.parent.childNodes.filter(child => child !== this); },
  };
}

async function settle() {
  await new Promise(resolve => setImmediate(resolve));
  await new Promise(resolve => setImmediate(resolve));
}

async function page(fetchImpl) {
  const ids = [
    'checkin-status', 'checkin-panel', 'checkin-progress', 'checkin-message', 'checkin-off',
    'checkin-form', 'checkin-choices', 'checkin-sleep', 'checkin-sleep-chunks',
    'checkin-sleep-add', 'checkin-answer-field', 'checkin-answer', 'checkin-save', 'checkin-questions',
    'checkin-skip', 'checkin-cancel', 'checkin-progress-bar', 'checkin-choice-hint',
  ];
  const nodes = new Map(ids.map(id => [id, element(id === 'checkin-form' ? 'form' : 'div')]));
  const document = {
    getElementById(id) { return nodes.get(id); },
    createElement(tagName) { return element(tagName); },
  };
  const formControls = [
    nodes.get('checkin-answer'), nodes.get('checkin-save'), nodes.get('checkin-skip'),
    nodes.get('checkin-cancel'), nodes.get('checkin-sleep-add'),
  ];
  nodes.get('checkin-form').querySelectorAll = selector => (
    selector === 'button, input, select' ? formControls : []
  );
  const window = new EventTarget();
  window.confirm = () => true;
  let signedOut = 0;
  window.addEventListener('mhm:signed-out', () => { signedOut += 1; });
  const navigation = [];
  const requests = [];
  vm.runInContext(source, vm.createContext({
    document,
    window,
    Event,
    location: { replace(url) { navigation.push(url); } },
    fetch: async (path, options) => {
      const request = {
        path,
        method: options.method,
        body: options.body ? JSON.parse(options.body) : undefined,
      };
      requests.push(request);
      return fetchImpl(request);
    },
  }));
  await settle();
  return { nodes, navigation, requests, signedOut: () => signedOut };
}


const questionnaire = { revision: 'revision-1', answered: 0, total: 3, questions: [
  { key: 'mood', type: 'scale_1_5', text: 'How is your mood?' },
  { key: 'breakfast', type: 'yes_no', text: 'Did you eat breakfast?' },
  { key: 'note', type: 'optional_text', text: 'Anything else?' },
] };
function fetchForm(onSubmit = () => Response.json({ completed: true, message: 'Thanks.' })) {
  return request => {
    if (request.path === '/api/checkins') return Response.json({ enabled: true, active: true });
    if (request.method === 'GET') return Response.json(questionnaire);
    return onSubmit(request);
  };
}
function cards(screen) { return screen.nodes.get('checkin-questions').childNodes; }

test('all questions appear together and changing choices does not submit', async () => {
  const screen = await page(fetchForm());
  assert.equal(cards(screen).length, 3);
  const mood = cards(screen)[0].childNodes[1].childNodes;
  assert.equal(mood[0].attributes['aria-label'], '1 of 5: Lowest');
  mood[0].listeners.click();
  mood[3].listeners.click();
  assert.equal(mood[0].attributes['aria-pressed'], 'false');
  assert.equal(mood[3].attributes['aria-pressed'], 'true');
  assert.equal(screen.requests.length, 2);
  assert.equal(screen.nodes.get('checkin-progress-bar').value, 1);
  cards(screen)[1].childNodes[1].childNodes[1].listeners.click();
  await screen.nodes.get('checkin-form').listeners.submit({ preventDefault() {} });
  assert.deepEqual(screen.requests.at(-1).body, { revision: 'revision-1', answers: { mood: '4', breakfast: 'no', note: null } });
  assert.equal(screen.nodes.get('checkin-form').hidden, true);
  assert.equal(screen.nodes.get('checkin-message').textContent, 'Thanks.');
});

test('pressing a selected card clears it and draft text survives failed submission', async () => {
  const screen = await page(fetchForm(() => { throw new Error('offline'); }));
  const mood = cards(screen)[0];
  mood.childNodes[1].childNodes[2].listeners.click();
  mood.childNodes[1].childNodes[2].listeners.click();
  assert.equal(mood.childNodes[1].childNodes[2].attributes['aria-pressed'], 'false');
  assert.equal(mood.childNodes.length, 2);
  assert.equal(screen.nodes.get('checkin-progress-bar').value, 0);
  const note = cards(screen)[2].childNodes[1];
  note.value = '  Still here  ';
  await screen.nodes.get('checkin-form').listeners.submit({ preventDefault() {} });
  assert.equal(note.value, '  Still here  ');
  assert.equal(screen.nodes.get('checkin-form').hidden, false);
  assert.match(screen.nodes.get('checkin-status').textContent, /may already be saved/);
  assert.equal(screen.requests.at(-1).body.answers.note, 'Still here');
});

test('submissions are single-flight until saving completes', async () => {
  let finish;
  const screen = await page(fetchForm(() => new Promise(resolve => { finish = resolve; })));
  cards(screen)[0].childNodes[1].childNodes[0].listeners.click();
  const submit = screen.nodes.get('checkin-form').listeners.submit;
  const pending = submit({ preventDefault() {} });
  await submit({ preventDefault() {} });
  assert.equal(screen.requests.filter(request => request.method === 'POST').length, 1);
  finish(Response.json({ completed: true }));
  await pending;
});

test('sleep questions start blank and serialize chosen periods', async () => {
  const screen = await page(request => {
    if (request.path === '/api/checkins') return Response.json({ enabled: true, active: true });
    if (request.method === 'GET') return Response.json({ revision: 'sleep', answered: 0, total: 1,
      questions: [{ key: 'sleep', type: 'time_pair', text: 'When did you sleep?' }] });
    return Response.json({ completed: true });
  });
  const question = cards(screen)[0];
  assert.equal(question.childNodes[1].childElementCount, 0);
  question.childNodes[2].listeners.click();
  await screen.nodes.get('checkin-form').listeners.submit({ preventDefault() {} });
  assert.equal(screen.requests.at(-1).body.answers.sleep, '11:00 PM-7:00 AM');
});

test('disabled and completed check-ins do not load a questionnaire', async () => {
  for (const result of [{ enabled: false }, { enabled: true, completed_today: true }]) {
    const screen = await page(() => Response.json(result));
    assert.equal(screen.requests.length, 1);
    assert.equal(screen.nodes.get('checkin-form').hidden, true);
  }
});

test('idle check-ins start before fetching questions', async () => {
  const screen = await page(request => {
    if (request.path.endsWith('/form')) return Response.json(questionnaire);
    return Response.json(request.method === 'GET' ? { enabled: true, active: false } : { enabled: true, active: true });
  });
  assert.deepEqual(screen.requests.map(request => request.method), ['GET', 'POST', 'GET']);
  assert.equal(cards(screen).length, 3);
});

test('expired sessions redirect and hide the form', async () => {
  const screen = await page(() => Response.json({ error: 'expired' }, { status: 401 }));
  assert.equal(screen.signedOut(), 1);
  assert.deepEqual(screen.navigation, ['login.html']);
});


test('yes/no cards can be deselected and submit as skipped', async () => {
  const screen = await page(fetchForm());
  const yesNo = cards(screen)[1].childNodes[1].childNodes;
  yesNo[1].listeners.click();
  assert.equal(yesNo[1].attributes['aria-pressed'], 'true');
  yesNo[1].listeners.click();
  assert.equal(yesNo[1].attributes['aria-pressed'], 'false');
  assert.equal(screen.nodes.get('checkin-progress-bar').value, 0);
  await screen.nodes.get('checkin-form').listeners.submit({ preventDefault() {} });
  assert.equal(screen.requests.at(-1).body.answers.breakfast, null);
});
