// Momentum Dash replica — new tab page logic.
// Saved data lives in chrome.storage.local (inside the browser, on this computer only).
// If the page is opened outside the extension (e.g. as a plain file), it falls back to localStorage.

// ---------- Storage helpers ----------
const hasChromeStorage =
  typeof chrome !== "undefined" && chrome.storage && chrome.storage.local;

function load(key) {
  if (hasChromeStorage) {
    return new Promise((resolve) =>
      chrome.storage.local.get(key, (result) => resolve(result[key]))
    );
  }
  const raw = localStorage.getItem(key);
  return Promise.resolve(raw ? JSON.parse(raw) : undefined);
}

function save(key, value) {
  if (hasChromeStorage) {
    return new Promise((resolve) =>
      chrome.storage.local.set({ [key]: value }, resolve)
    );
  }
  localStorage.setItem(key, JSON.stringify(value));
  return Promise.resolve();
}

function remove(key) {
  if (hasChromeStorage) {
    return new Promise((resolve) => chrome.storage.local.remove(key, resolve));
  }
  localStorage.removeItem(key);
  return Promise.resolve();
}

// Today's date as YYYY-MM-DD, used so the focus resets each day
function todayKey() {
  const d = new Date();
  return `${d.getFullYear()}-${d.getMonth() + 1}-${d.getDate()}`;
}

// ---------- Elements ----------
const clockEl = document.getElementById("clock");
const greetingEl = document.getElementById("greeting");
const nameForm = document.getElementById("name-form");
const nameInput = document.getElementById("name-input");
const focusSection = document.getElementById("focus-section");
const focusForm = document.getElementById("focus-form");
const focusInput = document.getElementById("focus-input");
const focusDisplay = document.getElementById("focus-display");
const focusText = document.getElementById("focus-text");
const focusCheck = document.getElementById("focus-check");
const focusClear = document.getElementById("focus-clear");
const todoToggle = document.getElementById("todo-toggle");
const todoPanel = document.getElementById("todo-panel");
const todoList = document.getElementById("todo-list");
const todoForm = document.getElementById("todo-form");
const todoInput = document.getElementById("todo-input");
const quoteEl = document.getElementById("quote");
const backgroundEl = document.getElementById("background");

let userName = "";

// ---------- Clock and greeting ----------
function partOfDay(hour) {
  if (hour < 12) return "morning";
  if (hour < 18) return "afternoon";
  return "evening";
}

function updateClock() {
  const now = new Date();
  const hh = String(now.getHours()).padStart(2, "0");
  const mm = String(now.getMinutes()).padStart(2, "0");
  clockEl.textContent = `${hh}:${mm}`;
  greetingEl.textContent = `Good ${partOfDay(now.getHours())}, ${userName || "friend"}.`;
}

// ---------- Name ----------
async function initName() {
  userName = (await load("name")) || "";
  if (!userName) {
    nameForm.classList.remove("hidden");
    focusSection.classList.add("hidden");
    nameInput.focus();
  }
  updateClock();
}

nameForm.addEventListener("submit", async (e) => {
  e.preventDefault();
  const value = nameInput.value.trim();
  if (!value) return;
  userName = value;
  await save("name", userName);
  nameForm.classList.add("hidden");
  focusSection.classList.remove("hidden");
  updateClock();
  focusInput.focus();
});

// Double-click the greeting to change the saved name
greetingEl.addEventListener("dblclick", () => {
  nameInput.value = userName;
  nameForm.classList.remove("hidden");
  focusSection.classList.add("hidden");
  nameInput.focus();
});

// ---------- Daily focus ----------
function showFocus(focus) {
  if (focus) {
    focusText.textContent = focus.text;
    focusCheck.checked = focus.done;
    focusDisplay.querySelector(".focus-row").classList.toggle("done", focus.done);
    focusForm.classList.add("hidden");
    focusDisplay.classList.remove("hidden");
  } else {
    focusInput.value = "";
    focusForm.classList.remove("hidden");
    focusDisplay.classList.add("hidden");
  }
}

async function initFocus() {
  const focus = await load("focus");
  // Only keep the focus if it was set today
  if (focus && focus.date === todayKey()) {
    showFocus(focus);
  } else {
    await remove("focus");
    showFocus(null);
  }
}

focusForm.addEventListener("submit", async (e) => {
  e.preventDefault();
  const text = focusInput.value.trim();
  if (!text) return;
  const focus = { text, done: false, date: todayKey() };
  await save("focus", focus);
  showFocus(focus);
});

focusCheck.addEventListener("change", async () => {
  const focus = await load("focus");
  if (!focus) return;
  focus.done = focusCheck.checked;
  await save("focus", focus);
  showFocus(focus);
});

focusClear.addEventListener("click", async () => {
  await remove("focus");
  showFocus(null);
  focusInput.focus();
});

// ---------- To-do list ----------
let todos = [];

function renderTodos() {
  todoList.innerHTML = "";
  todos.forEach((todo, index) => {
    const li = document.createElement("li");
    if (todo.done) li.classList.add("done");

    const checkbox = document.createElement("input");
    checkbox.type = "checkbox";
    checkbox.checked = todo.done;
    checkbox.addEventListener("change", () => {
      todos[index].done = checkbox.checked;
      save("todos", todos);
      renderTodos();
    });

    const span = document.createElement("span");
    span.textContent = todo.text; // textContent, not innerHTML, so typed text can't inject HTML

    const del = document.createElement("button");
    del.className = "icon-btn";
    del.type = "button";
    del.setAttribute("aria-label", "Delete to-do");
    del.innerHTML = "&times;";
    del.addEventListener("click", () => {
      todos.splice(index, 1);
      save("todos", todos);
      renderTodos();
    });

    li.append(checkbox, span, del);
    todoList.appendChild(li);
  });
}

async function initTodos() {
  todos = (await load("todos")) || [];
  renderTodos();
  const open = await load("todoOpen");
  todoPanel.classList.toggle("hidden", !open);
}

todoToggle.addEventListener("click", () => {
  const nowHidden = todoPanel.classList.toggle("hidden");
  save("todoOpen", !nowHidden);
  if (!nowHidden) todoInput.focus();
});

todoForm.addEventListener("submit", (e) => {
  e.preventDefault();
  const text = todoInput.value.trim();
  if (!text) return;
  todos.push({ text, done: false });
  save("todos", todos);
  todoInput.value = "";
  renderTodos();
});

// ---------- Quote of the day ----------
// Short public-domain quotes; one is picked per day so it stays the same all day.
const QUOTES = [
  "Well begun is half done. — Aristotle",
  "The secret of getting ahead is getting started. — Mark Twain",
  "It does not matter how slowly you go as long as you do not stop. — Confucius",
  "Energy and persistence conquer all things. — Benjamin Franklin",
  "Do what you can, with what you have, where you are. — Theodore Roosevelt",
  "Simplicity is the ultimate sophistication. — Leonardo da Vinci",
  "Whatever you are, be a good one. — Abraham Lincoln",
  "Act as if what you do makes a difference. It does. — William James",
];

function showQuote() {
  const d = new Date();
  const dayOfYear = Math.floor((d - new Date(d.getFullYear(), 0, 0)) / 86400000);
  quoteEl.textContent = QUOTES[dayOfYear % QUOTES.length];
}

// ---------- Background photo ----------
// A new landscape photo from Lorem Picsum (free, no API key) once per day.
// The day's date is used as the "seed" so the same photo shows all day.
function loadBackground() {
  const url = `https://picsum.photos/seed/${todayKey()}/1920/1080`;
  const img = new Image();
  img.onload = () => {
    backgroundEl.style.backgroundImage = `url("${url}")`;
  };
  // If it fails (e.g. offline), the CSS gradient stays as the background.
  img.src = url;
}

// ---------- Start ----------
loadBackground();
showQuote();
initName();
initFocus();
initTodos();
setInterval(updateClock, 1000);
