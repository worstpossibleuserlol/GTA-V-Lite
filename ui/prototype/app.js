"use strict";

const viewTitles = {
  overview: "Overview",
  compatibility: "Compatibility",
  gamedata: "Game data",
  graphics: "Graphics",
  controls: "Controls",
  diagnostics: "Diagnostics"
};

function showView(name) {
  if (!Object.prototype.hasOwnProperty.call(viewTitles, name)) return;
  document.querySelectorAll(".view").forEach((view) => {
    view.classList.toggle("active", view.id === "view-" + name);
  });
  document.querySelectorAll(".nav-item").forEach((button) => {
    const active = button.dataset.view === name;
    button.classList.toggle("active", active);
    button.setAttribute("aria-current", active ? "page" : "false");
  });
  document.getElementById("page-title").textContent = viewTitles[name];
}

document.querySelectorAll("[data-view]").forEach((button) => {
  button.addEventListener("click", () => showView(button.dataset.view));
});
document.querySelectorAll("[data-go]").forEach((button) => {
  button.addEventListener("click", () => showView(button.dataset.go));
});

const scale = document.getElementById("scale");
const scaleValue = document.getElementById("scale-value");
scale.addEventListener("input", () => {
  scaleValue.textContent = scale.value + "%";
});

document.getElementById("reset-graphics").addEventListener("click", () => {
  scale.value = "75";
  scaleValue.textContent = "75%";
  document.getElementById("fps").value = "60 FPS";
  document.getElementById("dynamic").checked = true;
  document.getElementById("graphics-message").textContent =
    "Preview values reset. Nothing was changed on an Android device.";
});

document.getElementById("import-demo").addEventListener("click", () => {
  document.getElementById("import-message").textContent =
    "Demo only: native Android folder selection is not implemented. No files were read or uploaded.";
});
