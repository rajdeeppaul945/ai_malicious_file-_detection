document.addEventListener("DOMContentLoaded", () => {
  document.querySelectorAll("[data-toggle-password]").forEach(btn => {
    btn.addEventListener("click", () => {
      const input = document.getElementById(btn.dataset.togglePassword);
      const visible = input.type === "text";
      input.type = visible ? "password" : "text";
      btn.textContent = visible ? "◉" : "◌";
      btn.setAttribute("aria-label", visible ? "Show password" : "Hide password");
    });
  });

  const fileInput = document.getElementById("fileInput");
  const fileName = document.getElementById("fileName");
  const dropZone = document.getElementById("dropZone");

  if (fileInput && fileName) {
    fileInput.addEventListener("change", () => {
      fileName.textContent = fileInput.files.length ? fileInput.files[0].name : "No file selected";
    });
    ["dragenter", "dragover"].forEach(evt => dropZone.addEventListener(evt, e => {
      e.preventDefault(); dropZone.classList.add("dragging");
    }));
    ["dragleave", "drop"].forEach(evt => dropZone.addEventListener(evt, e => {
      e.preventDefault(); dropZone.classList.remove("dragging");
    }));
    dropZone.addEventListener("drop", e => {
      if (e.dataTransfer.files.length) {
        fileInput.files = e.dataTransfer.files;
        fileName.textContent = e.dataTransfer.files[0].name;
      }
    });
  }

  const scanForm = document.getElementById("scanForm");
  const analyzeBtn = document.getElementById("analyzeBtn");
  if (scanForm && fileInput) {
    scanForm.addEventListener("submit", (e) => {
      if (!fileInput.files || fileInput.files.length === 0) {
        e.preventDefault();
        alert("Please choose a file to analyze.");
        return;
      }
      if (analyzeBtn) {
        analyzeBtn.textContent = "Analyzing file...";
        analyzeBtn.disabled = true;
      }
    });
  }
});
