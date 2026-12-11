"use strict";

const viewTitles = {
  home: "Home",
  data: "Game data",
  graphics: "Visual settings",
  controls: "Controls",
  device: "Device status"
};

function showView(name) {
  if (!Object.prototype.hasOwnProperty.call(viewTitles, name)) return;

  document.querySelectorAll(".view").forEach((view) => {
    view.classList.toggle("active", view.id === "view-" + name);
  });

  document.querySelectorAll(".nav-item").forEach((button) => {
    const active = button.dataset.view === name;
    button.classList.toggle("active", active);
    if (active) button.setAttribute("aria-current", "page");
    else button.removeAttribute("aria-current");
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

if (scale && scaleValue) {
  scale.addEventListener("input", () => {
    scaleValue.textContent = scale.value + "%";
  });
}

const resetGraphics = document.getElementById("reset-graphics");
if (resetGraphics) {
  resetGraphics.addEventListener("click", () => {
    scale.value = "70";
    scaleValue.textContent = "70%";
    document.getElementById("fps").value = "60 FPS";
    document.getElementById("dynamic").checked = true;
    document.getElementById("graphics-message").textContent =
      "Preview values reset. Nothing was changed on an Android device.";
  });
}

const importDemo = document.getElementById("import-demo");
if (importDemo) {
  importDemo.addEventListener("click", () => {
    document.getElementById("import-message").textContent =
      "Preview only: native Android folder selection is not implemented. No files were read or uploaded.";
  });
}
