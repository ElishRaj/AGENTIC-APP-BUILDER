// Todo List Core Logic
// Data Model & Persistence
let tasks = [];

class Task {
  /**
   * @param {string} id - UUID string
   * @param {string} text - Task description
   * @param {boolean} completed - Completion status
   */
  constructor(id, text, completed = false) {
    this.id = id;
    this.text = text;
    this.completed = completed;
  }
}

// UUID generator: use crypto.randomUUID if available, otherwise fallback
function uuidv4() {
  if (typeof crypto !== 'undefined' && crypto.randomUUID) {
    return crypto.randomUUID();
  }
  // Fallback: generate RFC4122 version 4 UUID manually
  // https://stackoverflow.com/a/2117523
  return 'xxxxxxxx-xxxx-4xxx-yxxx-xxxxxxxxxxxx'.replace(/[xy]/g, function (c) {
    const r = (Math.random() * 16) | 0;
    const v = c === 'x' ? r : (r & 0x3) | 0x8;
    return v.toString(16);
  });
}

function loadTasks() {
  const data = localStorage.getItem('todo-tasks');
  if (!data) {
    tasks = [];
    return;
  }
  try {
    const parsed = JSON.parse(data);
    // Ensure we create proper Task instances
    tasks = parsed.map(item => new Task(item.id, item.text, item.completed));
  } catch (e) {
    console.error('Failed to parse tasks from localStorage', e);
    tasks = [];
  }
}

function saveTasks() {
  const json = JSON.stringify(tasks);
  localStorage.setItem('todo-tasks', json);
}

// UI Rendering
let currentFilter = 'all'; // possible values: 'all', 'active', 'completed'

function renderTasks(filter = 'all') {
  const listEl = document.getElementById('task-list');
  if (!listEl) return;
  listEl.innerHTML = '';

  const filtered = tasks.filter(task => {
    if (filter === 'active') return !task.completed;
    if (filter === 'completed') return task.completed;
    return true; // all
  });

  filtered.forEach(task => {
    const li = document.createElement('li');
    li.dataset.id = task.id;
    if (task.completed) li.classList.add('completed');

    const span = document.createElement('span');
    span.className = 'task-text';
    span.textContent = task.text;

    const delBtn = document.createElement('button');
    delBtn.className = 'delete-btn';
    delBtn.setAttribute('aria-label', 'Delete task');
    delBtn.textContent = '✕';

    li.appendChild(span);
    li.appendChild(delBtn);
    listEl.appendChild(li);
  });
}

// Task Operations
function addTask(text) {
  const trimmed = text.trim();
  if (!trimmed) return;
  const newTask = new Task(uuidv4(), trimmed, false);
  tasks.push(newTask);
  saveTasks();
  renderTasks(currentFilter);
}

function toggleTask(id) {
  const task = tasks.find(t => t.id === id);
  if (!task) return;
  task.completed = !task.completed;
  saveTasks();
  renderTasks(currentFilter);
}

function deleteTask(id) {
  const index = tasks.findIndex(t => t.id === id);
  if (index === -1) return;
  tasks.splice(index, 1);
  saveTasks();
  renderTasks(currentFilter);
}

// Event Listeners & Integration
function initTodoApp() {
  const input = document.getElementById('new-task-input');
  const taskList = document.getElementById('task-list');
  const filterButtons = document.querySelectorAll('.filter-btn');

  if (input) {
    input.addEventListener('keydown', e => {
      if (e.key === 'Enter') {
        addTask(input.value);
        input.value = '';
        input.focus();
      } else if (e.key === 'Escape') {
        input.value = '';
      }
    });
  }

  if (taskList) {
    taskList.addEventListener('click', e => {
      const target = e.target;
      const li = target.closest('li');
      if (!li) return;
      const id = li.dataset.id;
      if (target.classList.contains('task-text')) {
        toggleTask(id);
      } else if (target.classList.contains('delete-btn')) {
        deleteTask(id);
      }
    });
  }

  filterButtons.forEach(btn => {
    btn.addEventListener('click', () => {
      const filter = btn.dataset.filter; // expects data-filter attribute
      if (!filter) return;
      currentFilter = filter;
      // update button active state
      filterButtons.forEach(b => b.classList.remove('active'));
      btn.classList.add('active');
      renderTasks(currentFilter);
    });
  });
}

// Initialize app
loadTasks();
renderTasks(currentFilter);
initTodoApp();

// Export functions for testing/debugging
window.renderTasks = renderTasks;
window.addTask = addTask;
window.toggleTask = toggleTask;
window.deleteTask = deleteTask;
window.deleteAll = () => {
  tasks = [];
  saveTasks();
  renderTasks(currentFilter);
};
