const fileInput = document.getElementById("file-input");
const dropzone = document.getElementById("dropzone");
const dropzoneTitle = document.getElementById("dropzone-title");
const dropzoneSub = document.getElementById("dropzone-sub");
const analyzeBtn = document.getElementById("analyze-btn");
const uploadForm = document.getElementById("upload-form");
const statusLine = document.getElementById("status-line");

const sidebar = document.getElementById("sidebar");
const sidebarToggle = document.getElementById("sidebar-toggle");
const sidebarScrim = document.getElementById("sidebar-scrim");

const fleetState = document.getElementById("fleet-state");
const fleetItems = {
  summary: document.getElementById("fleet-summary"),
  redflag: document.getElementById("fleet-redflag"),
  decision: document.getElementById("fleet-decision"),
};
const fleetStateLabels = {
  summary: document.getElementById("fleet-summary-state"),
  redflag: document.getElementById("fleet-redflag-state"),
  decision: document.getElementById("fleet-decision-state"),
};

const topbarFilename = document.getElementById("topbar-filename");
const topbarLatency = document.getElementById("topbar-latency");

const emptyState = document.getElementById("empty-state");
const reports = document.getElementById("reports");
const summaryOverview = document.getElementById("summary-overview");
const summaryPoints = document.getElementById("summary-points");
const redflagList = document.getElementById("redflag-list");
const redflagCount = document.getElementById("redflag-count");
const decisionList = document.getElementById("decision-list");
const downloadBtn = document.getElementById("download-btn");

let selectedFile = null;
let lastResult = null;

/* ---------- Mobile sidebar drawer ---------- */

function openSidebar() {
  sidebar.classList.add("is-open");
  sidebarScrim.classList.add("is-visible");
  sidebarToggle.setAttribute("aria-expanded", "true");
}

function closeSidebar() {
  sidebar.classList.remove("is-open");
  sidebarScrim.classList.remove("is-visible");
  sidebarToggle.setAttribute("aria-expanded", "false");
}

sidebarToggle.addEventListener("click", () => {
  sidebar.classList.contains("is-open") ? closeSidebar() : openSidebar();
});
sidebarScrim.addEventListener("click", closeSidebar);

/* ---------- File selection ---------- */

function setStatus(message, isError = false) {
  statusLine.textContent = message;
  statusLine.classList.toggle("is-error", isError);
}

function setSelectedFile(file) {
  if (!file) return;
  selectedFile = file;
  dropzoneTitle.textContent = file.name;
  dropzoneSub.textContent = `${(file.size / 1024).toFixed(0)} KB — ready to analyze`;
  analyzeBtn.disabled = false;
  setStatus("");
}

fileInput.addEventListener("change", (e) => setSelectedFile(e.target.files[0]));

["dragover", "dragenter"].forEach((evt) =>
  dropzone.addEventListener(evt, (e) => {
    e.preventDefault();
    dropzone.classList.add("drag-over");
  })
);
["dragleave", "drop"].forEach((evt) =>
  dropzone.addEventListener(evt, (e) => {
    e.preventDefault();
    dropzone.classList.remove("drag-over");
  })
);
dropzone.addEventListener("drop", (e) => {
  const file = e.dataTransfer.files[0];
  if (file) setSelectedFile(file);
});

/* ---------- Fleet status helpers ---------- */

function setFleet(status) {
  // status: "idle" | "running" | "done" | "error"
  const label = { idle: "Idle", running: "Analyzing…", done: "Complete", error: "Error" }[status];
  fleetState.textContent = label;

  Object.values(fleetItems).forEach((el) => el.classList.remove("is-active", "is-done"));
  Object.values(fleetStateLabels).forEach((el) => (el.textContent = "—"));

  if (status === "running") {
    Object.entries(fleetItems).forEach(([key, el]) => {
      el.classList.add("is-active");
      fleetStateLabels[key].textContent = "Running";
    });
  } else if (status === "done") {
    Object.entries(fleetItems).forEach(([key, el]) => {
      el.classList.add("is-done");
      fleetStateLabels[key].textContent = "Done";
    });
  }
}

/* ---------- Submit / analyze ---------- */

uploadForm.addEventListener("submit", async (e) => {
  e.preventDefault();
  if (!selectedFile) return;

  analyzeBtn.disabled = true;
  analyzeBtn.textContent = "Analyzing…";
  setStatus("Reading document and running three agents in parallel…");
  setFleet("running");
  topbarLatency.textContent = "";

  const startTime = performance.now();
  const formData = new FormData();
  formData.append("file", selectedFile);

  try {
    const response = await fetch("/analyze", { method: "POST", body: formData });
    const data = await response.json();

    if (data.error) {
      setStatus(data.error, true);
      setFleet("error");
      return;
    }

    const elapsedSeconds = ((performance.now() - startTime) / 1000).toFixed(1);
    lastResult = data;
    renderReports(data);
    setFleet("done");
    topbarFilename.textContent = data.filename;
    topbarLatency.textContent = `Total latency: ${elapsedSeconds}s`;
    setStatus(`Analysis complete — ${data.filename}`);
    closeSidebar();
  } catch (err) {
    setStatus(`Request failed: ${err.message}`, true);
    setFleet("error");
  } finally {
    analyzeBtn.disabled = false;
    analyzeBtn.textContent = "Analyze document";
  }
});

/* ---------- Rendering ---------- */

function priorityRank(value) {
  return { High: 0, Medium: 1, Low: 2 }[value] ?? 3;
}

function renderReports(data) {
  // Summary
  const summary = data.summary || {};
  summaryOverview.textContent = summary.overview || "N/A";
  summaryPoints.innerHTML = "";
  (summary.key_points || []).forEach((point) => {
    const li = document.createElement("li");
    li.textContent = point;
    summaryPoints.appendChild(li);
  });

  // Red flags
  const redflags = Array.isArray(data.redflags) ? data.redflags : [];
  redflagCount.textContent = redflags.length === 1 ? "1 RISK" : `${redflags.length} RISKS`;
  redflagList.innerHTML = "";
  redflags
    .slice()
    .sort((a, b) => priorityRank(a.severity) - priorityRank(b.severity))
    .forEach((item) => {
      const sevClass = `sev-${(item.severity || "low").toLowerCase()}`;
      const card = document.createElement("div");
      card.className = `finding finding-redflag ${sevClass}`;
      card.innerHTML = `
        <div class="finding-top">
          <span class="severity-tag">${item.severity || "Low"}</span>
        </div>
        <p class="finding-title">${escapeHtml(item.issue || "Untitled")}</p>
        <p class="finding-detail">${escapeHtml(item.detail || "")}</p>
      `;
      redflagList.appendChild(card);
    });
  if (redflags.length === 0) {
    redflagList.innerHTML = `<p class="finding-detail">No notable risks detected.</p>`;
  }

  // Decisions (already ranked by the agent, highest priority first)
  const decisions = Array.isArray(data.decisions) ? data.decisions : [];
  decisionList.innerHTML = "";
  decisions.forEach((item, index) => {
    const priClass = `pri-${(item.priority || "low").toLowerCase()}`;
    const card = document.createElement("div");
    card.className = `finding finding-decision ${priClass}`;
    card.innerHTML = `
      <div class="finding-top">
        <span class="severity-tag">${item.priority || "Low"}</span>
        <span class="finding-rank">P${index + 1}</span>
      </div>
      <p class="finding-title">${escapeHtml(item.action || "Untitled")}</p>
      <p class="finding-detail">${escapeHtml(item.detail || "")}</p>
    `;
    decisionList.appendChild(card);
  });
  if (decisions.length === 0) {
    decisionList.innerHTML = `<p class="finding-detail">No action items detected.</p>`;
  }

  emptyState.hidden = true;
  reports.hidden = false;

  // Restart the card entrance animation on each new analysis
  document.querySelectorAll(".report-card").forEach((card) => {
    card.style.animation = "none";
    void card.offsetWidth;
    card.style.animation = "";
  });
}

function escapeHtml(str) {
  const div = document.createElement("div");
  div.textContent = str;
  return div.innerHTML;
}

/* ---------- Download ---------- */

downloadBtn.addEventListener("click", () => {
  if (!lastResult) return;
  const { filename, summary = {}, redflags = [], decisions = [] } = lastResult;

  const lines = [];
  lines.push("=== DOCUMENT ANALYSIS ===");
  lines.push("");
  lines.push(`File: ${filename}`);
  lines.push("");
  lines.push("Summary:");
  lines.push(summary.overview || "N/A");
  (summary.key_points || []).forEach((p) => lines.push(`  - ${p}`));
  lines.push("");
  lines.push("Red Flags:");
  if (redflags.length === 0) lines.push("  None detected.");
  redflags.forEach((r) => lines.push(`  [${r.severity}] ${r.issue} — ${r.detail}`));
  lines.push("");
  lines.push("Decisions (by priority):");
  if (decisions.length === 0) lines.push("  None detected.");
  decisions.forEach((d, i) => lines.push(`  P${i + 1} [${d.priority}] ${d.action} — ${d.detail}`));

  const blob = new Blob([lines.join("\n")], { type: "text/plain" });
  const url = URL.createObjectURL(blob);
  const a = document.createElement("a");
  a.href = url;
  a.download = "document_analysis.txt";
  a.click();
  URL.revokeObjectURL(url);
});
