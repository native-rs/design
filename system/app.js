"use strict";

const $ = id => document.getElementById(id);
const pages = Object.fromEntries([...document.querySelectorAll("[data-page]")].map(page => [page.id, page]));
const navigation = [...document.querySelectorAll(".sections a")];

function showPage() {
  const requested = location.hash.slice(1);
  const current = Object.hasOwn(pages, requested) ? requested : "clip";
  for (const [id, page] of Object.entries(pages)) page.hidden = id !== current;
  for (const link of navigation) {
    if (link.hash === "#" + current) link.setAttribute("aria-current", "page");
    else link.removeAttribute("aria-current");
  }
  window.scrollTo(0, 0);
  paintIcons(pages[current]);
}
window.addEventListener("hashchange", showPage);
window.addEventListener("resize", () => paintIcons());

function button(label, kind, glyph, action) {
  const control = document.createElement("button");
  control.type = "button";
  control.className = "button " + kind;
  if (glyph) control.append(iconElement(glyph));
  control.append(label);
  if (action) control.addEventListener("click", action);
  return control;
}

function node(tag, className, value) {
  const element = document.createElement(tag);
  if (className) element.className = className;
  if (value) element.textContent = value;
  return element;
}

const examples = [...$("sample-list").querySelectorAll(".example-row")];
for (const row of examples) {
  row.setAttribute("aria-pressed", String(row.classList.contains("is-selected")));
  row.addEventListener("click", () => {
    for (const item of examples) {
      item.classList.toggle("is-selected", item === row);
      item.setAttribute("aria-pressed", String(item === row));
    }
  });
}
for (const [id, compact] of [["sample-normal", false], ["sample-compact", true]]) {
  $(id).addEventListener("click", () => {
    $("sample-list").classList.toggle("compact", compact);
    $("sample-normal").setAttribute("aria-pressed", String(!compact));
    $("sample-compact").setAttribute("aria-pressed", String(compact));
  });
}
$("sample-switch").addEventListener("click", () => {
  const control = $("sample-switch");
  const checked = control.getAttribute("aria-checked") !== "true";
  control.setAttribute("aria-checked", String(checked));
  control.querySelector(".switch-label").textContent = checked ? "Вкл" : "Выкл";
  $("sample-list").classList.toggle("no-rules", !checked);
});
$("focus-example").addEventListener("click", () => {
  const control = $("focus-example");
  const active = control.classList.toggle("is-previewing");
  control.textContent = active ? "Скрыть фокус" : "Проверить фокус";
});
$("focus-example").addEventListener("blur", () => {
  $("focus-example").classList.remove("is-previewing");
  $("focus-example").textContent = "Проверить фокус";
});

const history = [
  { id: "release", group: "Сегодня", type: "Текст", icon: "text", time: "14:28", title: "Заметка к выпуску",
    content: "Заметка к выпуску\n\nПроверить перенос из папки с длинным именем.\nОбновить список горячих клавиш.\nПриложить снимок рабочего окна." },
  { id: "project", group: "Сегодня", type: "Путь", icon: "folder", time: "14:20", title: "C:\\Work\\native\\render", content: "C:\\Work\\native\\render", pinned: true },
  { id: "command", group: "Сегодня", type: "Команда", icon: "code", time: "13:56", title: "cargo test --locked", content: "cargo test --locked", pinned: true },
  { id: "link", group: "Сегодня", type: "Ссылка", icon: "link", time: "12:04", title: "Правила интерфейсов", content: "https://github.com/native-rs/design/blob/main/INTERFACE.md" },
  { id: "asset", group: "Вчера", type: "Имя файла", icon: "file", time: "18:12", title: "layout-variants.png", content: "layout-variants.png" },
  { id: "message", group: "Вчера", type: "Текст", icon: "text", time: "16:07", title: "Список окон",
    content: "Редактор, документация и проводник. Документацию разместить справа." }
];
const clip = { selected: "release", pinsOnly: false, filter: "" };

function matchingHistory() {
  return history.filter(item =>
    (!clip.pinsOnly || item.pinned) &&
    (item.title + "\n" + item.content).toLocaleLowerCase("ru").includes(clip.filter)
  );
}

function showClip() {
  const list = $("clip-list"), entry = $("clip-entry");
  const items = matchingHistory();
  $("clip-count").textContent = String(items.length) + " из " + history.length;
  list.replaceChildren();
  entry.replaceChildren();
  const current = items.find(item => item.id === clip.selected) ?? items[0];
  if (!current) {
    clip.selected = null;
    list.removeAttribute("aria-activedescendant");
    entry.append(node("p", "empty", "По этому запросу ничего нет."));
    return;
  }
  clip.selected = current.id;
  list.setAttribute("aria-activedescendant", "clip-item-" + current.id);

  let group;
  for (const item of items) {
    if (item.group !== group) {
      group = item.group;
      const title = node("div", "clip-group", group);
      title.setAttribute("role", "presentation");
      list.append(title);
    }
    const row = node("div", "clip-item");
    row.id = "clip-item-" + item.id;
    row.setAttribute("role", "option");
    row.setAttribute("aria-selected", String(item.id === clip.selected));
    const text = node("span", "row-text");
    text.append(node("span", "row-title", item.title), node("small", "row-kind", item.type));
    const badge = node("span", "row-badge");
    badge.append(iconElement(item.icon));
    row.append(badge, text);
    if (item.pinned) {
      const pin = node("span", "row-pin");
      pin.setAttribute("aria-label", "Закреплено");
      pin.append(iconElement("pin"));
      row.append(pin);
    } else {
      row.append(node("span", "row-time", item.time));
    }
    row.addEventListener("click", () => {
      clip.selected = item.id;
      $("clip-status").textContent = "";
      showClip();
      list.focus();
    });
    list.append(row);
  }
  const heading = node("header", "entry-heading");
  const meta = node("div", "entry-meta");
  meta.append(node("span", "", current.type), node("span", "", current.group + ", " + current.time));
  const isLiteral = current.title === current.content;
  if (!isLiteral) heading.append(node("h2", "", current.title));
  heading.append(meta);
  const titlePrefix = current.title + "\n\n";
  const body = current.content.startsWith(titlePrefix) ? current.content.slice(titlePrefix.length) : current.content;
  const content = node("div", "entry-content" + (["code", "folder"].includes(current.icon) ? " is-code" : ""), body);
  const actions = node("div", "entry-actions");
  const copy = button("Скопировать", "primary", "copy", () => copyEntry(current));
  const pin = button(current.pinned ? "Открепить" : "Закрепить", "quiet", "pin", () => {
    current.pinned = !current.pinned;
    $("clip-status").textContent = current.pinned ? "Закреплено" : "Откреплено";
    showClip();
    if (items.length) list.focus();
  });
  const key = node("kbd", "copy-key", "Enter");
  key.setAttribute("aria-hidden", "true");
  copy.append(key);
  actions.append(pin, copy);
  entry.append(heading, content, actions);
  paintIcons(pages.clip);
}

async function copyEntry(item) {
  if (!item) return;
  try {
    await navigator.clipboard.writeText(item.content);
    $("clip-status").textContent = "Скопировано в буфер";
  } catch {
    $("clip-status").textContent = "Выдели текст и нажми Ctrl+C";
  }
}

$("clip-query").addEventListener("input", event => {
  clip.selected = null;
  clip.filter = event.target.value.trim().toLocaleLowerCase("ru");
  $("clip-status").textContent = "";
  showClip();
});
$("clip-query").addEventListener("keydown", event => {
  if (event.key !== "ArrowDown" || !clip.selected) return;
  event.preventDefault();
  $("clip-list").focus();
});
$("toggle-pins").addEventListener("click", event => {
  clip.pinsOnly = !clip.pinsOnly;
  event.currentTarget.setAttribute("aria-pressed", String(clip.pinsOnly));
  $("clip-status").textContent = "";
  showClip();
});
$("clip-list").addEventListener("keydown", event => {
  const items = matchingHistory();
  if (!items.length) return;
  let index = items.findIndex(item => item.id === clip.selected);
  if (event.key === "Enter") {
    event.preventDefault();
    copyEntry(items[index]);
    return;
  }
  if (event.key === "ArrowDown") index = Math.min(index + 1, items.length - 1);
  else if (event.key === "ArrowUp") index = Math.max(index - 1, 0);
  else if (event.key === "Home") index = 0;
  else if (event.key === "End") index = items.length - 1;
  else return;
  event.preventDefault();
  clip.selected = items[index].id;
  $("clip-status").textContent = "";
  showClip();
  $("clip-item-" + clip.selected).scrollIntoView({ block: "nearest" });
});

const layoutPresets = [
  { name: "Главное и два рядом", columns: "1.55fr 1fr", rows: "1fr 1fr", areas: ["a b", "a c"] },
  { name: "Две равные области", columns: "1fr 1fr", rows: "1fr", areas: ["a b"] },
  { name: "Три колонки", columns: "1fr 1fr 1fr", rows: "1fr", areas: ["a b c"] }
];
const windowIcons = { "Редактор": "code", "Документация": "file", "Проводник": "folder" };
const windowNames = Object.keys(windowIcons);
const shift = { preset: 0, assignments: [...windowNames], applied: false };

function gridLayout(element, preset) {
  element.style.gridTemplateColumns = preset.columns;
  element.style.gridTemplateRows = preset.rows;
  element.style.gridTemplateAreas = preset.areas.map(area => '"' + area + '"').join(" ");
}

function layoutSlots(preset) {
  return [...new Set(preset.areas.join(" ").split(" "))];
}

function showShift() {
  const screen = $("screen-zones"), choices = $("layout-options");
  screen.replaceChildren();
  choices.replaceChildren();
  const preset = layoutPresets[shift.preset];
  gridLayout(screen, preset);
  layoutSlots(preset).forEach((letter, index) => {
    const zone = node("div", "zone");
    zone.style.gridArea = letter;
    const label = node("label");
    const number = node("span", "zone-number", String(index + 1));
    number.setAttribute("aria-hidden", "true");
    const select = node("select");
    select.setAttribute("aria-label", "Приложение в области " + (index + 1));
    for (const name of windowNames) select.append(new Option(name, name));
    select.value = shift.assignments[index];
    select.addEventListener("change", () => {
      const other = shift.assignments.indexOf(select.value);
      [shift.assignments[index], shift.assignments[other]] = [shift.assignments[other], shift.assignments[index]];
      shift.applied = false;
      $("shift-status").textContent = "Раскладка изменена";
      showShift();
      screen.querySelectorAll("select")[index].focus();
    });
    const controls = node("div", "zone-controls");
    controls.append(iconElement(windowIcons[shift.assignments[index]]), select);
    label.append(controls);
    zone.append(label, number);
    screen.append(zone);
  });
  layoutPresets.forEach((value, index) => {
    const control = node("button", "layout-option");
    control.type = "button";
    control.setAttribute("aria-pressed", String(shift.preset === index));
    const mini = node("span", "layout-glyph");
    mini.setAttribute("aria-hidden", "true");
    gridLayout(mini, value);
    for (const letter of layoutSlots(value)) {
      const slot = node("i");
      slot.style.gridArea = letter;
      mini.append(slot);
    }
    control.append(mini, value.name);
    control.addEventListener("click", () => {
      shift.preset = index;
      shift.applied = false;
      $("shift-status").textContent = "";
      showShift();
      choices.children[index].focus();
    });
    choices.append(control);
  });
  $("apply-layout").disabled = shift.applied;
}
$("apply-layout").addEventListener("click", () => {
  shift.applied = true;
  $("shift-status").textContent = "Раскладка применена в прототипе";
  $("apply-layout").disabled = true;
  $("layout-options").children[shift.preset].focus();
});

const transferFiles = [
  { name: "Записи экрана", size: 540 },
  { name: "Интерфейсные схемы", size: 360 },
  { name: "Комплект иконок", size: 190 }
];
const transferTotal = transferFiles.reduce((sum, file) => sum + file.size, 0);
const transport = { count: 405, state: "paused", timer: null };

function currentTransfer() {
  let total = 0;
  for (const file of transferFiles) {
    total += file.size;
    if (transport.count < total) return file;
  }
  return transferFiles.at(-1);
}

function showFlow() {
  const active = currentTransfer();
  const percent = Math.floor(100 * transport.count / transferTotal);
  const stopped = transport.state === "stopped";
  const complete = transport.state === "complete";
  const ended = stopped || complete;
  $("flow-file").textContent = complete ? "Копирование завершено" : stopped ? "Копирование остановлено" : active.name;
  $("flow-summary").textContent = transport.count + " из " + transferTotal + " МБ";
  $("flow-percent").textContent = percent + "%";
  $("flow-progress").value = percent;
  $("flow-target").textContent = "В D:\\Архив\\native";
  $("flow-speed").textContent = transport.state === "running" ? "48 МБ/с" : transport.state === "paused" ? "На паузе" : "";
  $("queue-count").textContent = transferFiles.length + " файла";
  const queue = $("flow-queue");
  queue.replaceChildren();
  let end = 0;
  for (const file of transferFiles) {
    end += file.size;
    const item = node("li");
    const start = end - file.size;
    const status = transport.count >= end ? "Готово"
      : stopped ? "Прервано" : transport.count > start ? (transport.state === "paused" ? "Пауза" : "Копируется") : "Ожидает";
    item.append(node("span", "", file.name), node("span", "", status));
    queue.append(item);
  }
  $("cancel-flow").disabled = ended;
  const primary = $("flow-primary");
  const running = transport.state === "running";
  primary.replaceChildren(iconElement(running ? "pause" : "play"), ended ? "Начать заново" : running ? "Пауза" : "Продолжить");
  paintIcons(pages.flow);
}

function startTransfer() {
  transport.state = "running";
  $("flow-status").textContent = "Копирование началось";
  showFlow();
  transport.timer = window.setInterval(() => {
    transport.count = Math.min(transferTotal, transport.count + 24);
    if (transport.count === transferTotal) {
      clearInterval(transport.timer);
      transport.timer = null;
      transport.state = "complete";
      $("flow-status").textContent = "Копирование завершено";
    }
    showFlow();
  }, 500);
}

$("flow-primary").addEventListener("click", () => {
  if (transport.state === "running") {
    clearInterval(transport.timer);
    transport.timer = null;
    transport.state = "paused";
    $("flow-status").textContent = "На паузе";
    showFlow();
  } else {
    if (transport.state === "stopped" || transport.state === "complete") transport.count = 0;
    startTransfer();
  }
});
$("cancel-flow").addEventListener("click", () => {
  const dialog = $("cancel-dialog");
  dialog.returnValue = "";
  dialog.showModal();
});
$("cancel-dialog").addEventListener("close", event => {
  if (event.currentTarget.returnValue !== "stop") return;
  clearInterval(transport.timer);
  transport.timer = null;
  transport.state = "stopped";
  $("flow-status").textContent = "Остановлено";
  showFlow();
});

showClip();
showShift();
showFlow();
showPage();
