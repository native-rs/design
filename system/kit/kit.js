"use strict";

Object.assign(iconGeometry, {
  more: { circles: [[5, 10, .45], [10, 10, .45], [15, 10, .45]] },
  trash: { paths: [
    [[3.5, 5.5], [16.5, 5.5]], [[7.3, 5.4], [7.3, 3.5], [12.7, 3.5], [12.7, 5.4]],
    [[5.3, 6], [6.2, 16.4], [13.8, 16.4], [14.7, 6]],
    [[8.6, 8.4], [8.8, 13.4]], [[11.4, 8.4], [11.2, 13.4]]
  ]},
  warning: { paths: [
    [[10, 3.1], [17.5, 16], [2.5, 16], [10, 3.1]], [[10, 7.3], [10, 11.4]]
  ], circles: [[10, 13.7, .23]] }
});

function node(tag, className, content) {
  const element = document.createElement(tag);
  if (className) element.className = className;
  if (content) element.textContent = content;
  return element;
}

const palette = getComputedStyle(document.documentElement);
for (const [role, label] of [
  ["surface", "Поверхность"], ["stage", "Подложка"], ["hover", "Наведение"],
  ["selection", "Выделение"], ["rule", "Разделитель"], ["muted", "Вторичный текст"],
  ["ink", "Текст и действие"]
]) {
  const value = palette.getPropertyValue("--" + role).trim();
  const tile = node("div");
  const color = node("span", "swatch-color");
  color.style.background = value;
  tile.append(color, node("strong", null, label), node("small", null, value));
  document.querySelector("#swatches").append(tile);
}

for (const [role, label] of [["success", "Успех"], ["warning", "Предупреждение"], ["danger", "Ошибка / удаление"]]) {
  const value = palette.getPropertyValue("--" + role).trim();
  const item = node("div");
  const color = document.createElement("i");
  color.style.background = value;
  item.append(color, node("strong", null, label), node("small", null, value));
  document.querySelector("#semantics").append(item);
}

for (const size of [4, 8, 12, 16, 24, 32, 48]) {
  const item = node("div");
  const mark = document.createElement("i");
  mark.style.width = size + "px";
  item.append(mark, node("span", null, String(size)));
  document.querySelector("#spacing").append(item);
}

for (const [name, label] of [
  ["search", "Поиск"], ["copy", "Копировать"], ["pin", "Закрепить"], ["file", "Файл"],
  ["folder", "Папка"], ["window", "Окно"], ["layouts", "Раскладка"],
  ["transfer", "Перенос"], ["more", "Ещё"]
]) {
  const item = node("div");
  item.append(iconElement(name), node("span", null, label));
  document.querySelector("#icon-set").append(item);
}

for (const [variant, label, usage, sample] of [
  ["primary", "Основная", "Главный шаг", "Применить"],
  ["secondary", "Вторичная", "Альтернатива", "Отмена"],
  ["quiet", "Тихая", "Панель или строка", "Показать"],
  ["danger", "Опасная", "Прерывание или удаление", "Удалить"]
]) {
  const row = node("tr");
  const heading = node("th", null, label);
  heading.scope = "row";
  heading.append(node("small", null, usage));
  row.append(heading);
  for (const state of ["", "is-hover", "is-pressed", "is-focus", "is-disabled"]) {
    const cell = node("td");
    cell.append(node("span", ["button", variant, state].join(" ").trim(), sample));
    row.append(cell);
  }
  document.querySelector("#button-matrix").append(row);
}

for (const [id, label, value, message] of [
  ["default", "По умолчанию", "Архив", "Имя папки"],
  ["focus", "Фокус", "Архив", "Готово к вводу"],
  ["error", "Ошибка", "Архив / 2026", "Убери символ / из имени."],
  ["disabled", "Недоступно", "Архив", "Имя задано системой."]
]) {
  const field = node("label", "field", label);
  const input = document.createElement("input");
  input.type = "text";
  input.value = value;
  input.disabled = id === "disabled";
  if (id === "focus") input.classList.add("is-focus");
  if (id === "error") input.setAttribute("aria-invalid", "true");
  const hint = node("small", id === "error" ? "error-text" : null, message);
  hint.id = "field-hint-" + id;
  input.setAttribute("aria-describedby", hint.id);
  field.append(input, hint);
  document.querySelector("#field-grid").append(field);
}

document.querySelector("#mixed").indeterminate = true;
document.querySelector("#pin").addEventListener("click", event => {
  const button = event.currentTarget;
  button.setAttribute("aria-pressed", String(button.getAttribute("aria-pressed") !== "true"));
});

const tabs = Array.from(document.querySelectorAll("[role=tab]"));
function selectTab(active) {
  for (const tab of tabs) {
    const selected = tab === active;
    tab.setAttribute("aria-selected", String(selected));
    tab.tabIndex = selected ? 0 : -1;
    document.getElementById(tab.getAttribute("aria-controls")).hidden = !selected;
  }
}
tabs.forEach((tab, index) => {
  tab.addEventListener("click", () => selectTab(tab));
  tab.addEventListener("keydown", event => {
    const positions = { ArrowRight: index + 1, ArrowLeft: index - 1, Home: 0, End: tabs.length - 1 };
    if (!Object.hasOwn(positions, event.key)) return;
    event.preventDefault();
    const next = tabs[(positions[event.key] + tabs.length) % tabs.length];
    selectTab(next);
    next.focus();
  });
});

const rows = document.querySelectorAll(".list-row");
for (const row of rows) {
  row.addEventListener("click", () => rows.forEach(item => {
    item.setAttribute("aria-pressed", String(item === row));
  }));
}

document.querySelector("#focus-search").addEventListener("click", () => document.querySelector("#kit-search").focus());
document.addEventListener("keydown", event => {
  if ((event.ctrlKey || event.metaKey) && event.key.toLowerCase() === "f" &&
      document.querySelector("#fields").contains(document.activeElement)) {
    event.preventDefault();
    document.querySelector("#kit-search").focus();
  }
});

const menu = document.querySelector("#action-menu");
for (const trigger of document.querySelectorAll('[popovertarget="action-menu"]')) {
  trigger.addEventListener("click", () => {
    const bounds = trigger.getBoundingClientRect();
    menu.style.left = Math.max(8, Math.min(bounds.left, innerWidth - 200)) + "px";
    menu.style.top = (bounds.bottom + 5 > innerHeight - 80 ? Math.max(8, bounds.top - 80) : bounds.bottom + 5) + "px";
  });
}
menu.addEventListener("toggle", () => {
  if (menu.matches(":popover-open")) paintIcons(menu);
});

const toast = document.querySelector("#toast");
let toastTimer;
function notify(message) {
  clearTimeout(toastTimer);
  toast.hidden = false;
  toast.value = message;
  toastTimer = setTimeout(() => { toast.hidden = true; }, 2500);
}

for (const button of document.querySelectorAll("[data-flash]")) {
  button.addEventListener("click", () => {
    if (menu.matches(":popover-open")) menu.hidePopover();
    notify(button.dataset.flash);
  });
}

const progress = document.querySelector("#progress");
const percent = document.querySelector("#percent");
const pause = document.querySelector("#pause");
let paused = false;
pause.addEventListener("click", () => {
  paused = !paused;
  pause.replaceChildren(iconElement(paused ? "play" : "pause"), paused ? "Продолжить" : "Пауза");
  paintIcons(pause);
  if (!paused && progress.value < progress.max) {
    progress.value = Math.min(progress.value + 8, progress.max);
    percent.textContent = progress.value + "%";
  }
});

const dialog = document.querySelector("#confirm");
document.querySelector("#dialog-open").addEventListener("click", () => {
  dialog.returnValue = "";
  dialog.showModal();
});
dialog.addEventListener("close", () => {
  if (dialog.returnValue === "stop") notify("Копирование остановлено");
});

paintIcons();
