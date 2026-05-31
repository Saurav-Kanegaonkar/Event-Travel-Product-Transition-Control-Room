const files = {
  bets: "data/product_bets.csv",
  launches: "data/launches.csv",
  priority: "analysis/outputs/priority_queue.csv",
  backlog: "data/backlog_items.csv",
  sprints: "data/sprint_plan.csv",
  kpis: "data/kpi_tree.csv",
  updates: "data/stakeholder_updates.csv",
};

function parseCsv(text) {
  const rows = [];
  let cell = "";
  let row = [];
  let inQuotes = false;

  for (let index = 0; index < text.length; index += 1) {
    const char = text[index];
    const next = text[index + 1];

    if (char === '"' && inQuotes && next === '"') {
      cell += '"';
      index += 1;
    } else if (char === '"') {
      inQuotes = !inQuotes;
    } else if (char === "," && !inQuotes) {
      row.push(cell);
      cell = "";
    } else if ((char === "\n" || char === "\r") && !inQuotes) {
      if (char === "\r" && next === "\n") index += 1;
      row.push(cell);
      if (row.some((value) => value.length)) rows.push(row);
      row = [];
      cell = "";
    } else {
      cell += char;
    }
  }

  if (cell.length || row.length) {
    row.push(cell);
    rows.push(row);
  }

  const headers = rows.shift();
  return rows.map((values) =>
    Object.fromEntries(headers.map((header, index) => [header, values[index] || ""]))
  );
}

async function loadCsv(path) {
  const response = await fetch(path);
  if (!response.ok) throw new Error(`Unable to load ${path}`);
  return parseCsv(await response.text());
}

function number(value) {
  return Number.parseFloat(value || "0");
}

function metric(label, value, detail) {
  return `<article><span>${label}</span><strong>${value}</strong><em>${detail}</em></article>`;
}

function badge(value) {
  const numeric = number(value);
  const tone = numeric >= 80 ? "good" : numeric >= 65 ? "watch" : "risk";
  return `<span class="score ${tone}">${value}</span>`;
}

function renderMetrics(data) {
  const launches = data.launches.length;
  const avgReadiness = Math.round(
    data.launches.reduce((sum, launch) => sum + number(launch.readiness_score), 0) / launches
  );
  const blockers = data.launches.reduce((sum, launch) => sum + number(launch.blockers), 0);
  const committed = data.sprints.reduce((sum, sprint) => sum + number(sprint.committed_points), 0);
  const capacity = data.sprints.reduce((sum, sprint) => sum + number(sprint.capacity_points), 0);
  const topBet = [...data.bets].sort((a, b) => number(b.priority_score) - number(a.priority_score))[0];

  document.querySelector("#metric-strip").innerHTML = [
    metric("Launches modeled", launches, "client transition portfolio"),
    metric("Avg readiness", avgReadiness, "weighted PM health score"),
    metric("Open blockers", blockers, "scrum review candidates"),
    metric("Sprint load", `${committed}/${capacity}`, "points committed"),
  ].join("");

  document.querySelector("#hero-decision").textContent = `${topBet.decision}: ${topBet.initiative}`;
  document.querySelector("#hero-tradeoff").textContent = topBet.tradeoff;
}

function renderRoadmap(data) {
  const sorted = [...data.bets].sort((a, b) => number(b.priority_score) - number(a.priority_score));
  document.querySelector("#roadmap-table").innerHTML = sorted
    .map(
      (bet) => `
        <tr>
          <td><strong>${bet.initiative}</strong><small>${bet.objective}</small></td>
          <td>${bet.product_area}</td>
          <td>${badge(bet.priority_score)}</td>
          <td>${bet.decision}</td>
        </tr>
      `
    )
    .join("");

  const top = sorted[0];
  const second = sorted[1];
  document.querySelector("#roadmap-readout").innerHTML = `
    <p><strong>${top.initiative}</strong> is the strongest next build because it combines high confidence, fast delivery, and the largest launch-risk reduction.</p>
    <p>The second bet, <strong>${second.initiative}</strong>, should run in the same operating review because hotel cutoff misses create visible client risk.</p>
    <div class="callout">
      <span>PM evidence</span>
      <p>${top.prd_section}</p>
    </div>
    <div class="decision-list">
      ${sorted
        .slice(0, 4)
        .map(
          (bet) => `
          <div>
            <b>${bet.bet_id}</b>
            <span>${bet.tradeoff}</span>
          </div>
        `
        )
        .join("")}
    </div>
  `;
}

function renderTransition(data) {
  const sorted = [...data.priority].sort((a, b) => number(b.priority_score) - number(a.priority_score));
  document.querySelector("#launch-table").innerHTML = sorted
    .slice(0, 8)
    .map(
      (launch) => `
        <tr>
          <td><strong>${launch.event_name}</strong><small>${launch.client_segment} | ${launch.owner}</small></td>
          <td>${badge(launch.readiness_score)}</td>
          <td><span class="score risk">${launch.risk_score}</span><small>${launch.blockers} blockers</small></td>
          <td>${launch.next_scrum_action}</td>
        </tr>
      `
    )
    .join("");

  document.querySelector("#sprint-plan").innerHTML = data.sprints
    .map(
      (sprint) => `
        <section class="mini-card">
          <div>
            <b>${sprint.sprint} | ${sprint.ceremony}</b>
            <span>${sprint.squad}</span>
          </div>
          <p>${sprint.top_backlog_item}</p>
          <dl>
            <dt>Capacity</dt><dd>${sprint.committed_points}/${sprint.capacity_points} points</dd>
            <dt>Blocked</dt><dd>${sprint.blocked_points} points</dd>
            <dt>Decision</dt><dd>${sprint.decision_needed}</dd>
          </dl>
        </section>
      `
    )
    .join("");
}

function renderPrd(data) {
  document.querySelector("#prd-backlog").innerHTML = data.backlog
    .map(
      (item) => `
        <section class="mini-card">
          <div>
            <b>${item.item_id} | ${item.initiative}</b>
            <span>${item.priority} | ${item.sprint} | ${item.status}</span>
          </div>
          <p>${item.user_story}</p>
          <small>${item.acceptance_criteria}</small>
        </section>
      `
    )
    .join("");

  document.querySelector("#kpi-tree").innerHTML = data.kpis
    .map(
      (kpi) => `
        <section class="mini-card">
          <div>
            <b>${kpi.kpi}</b>
            <span>${kpi.level} | ${kpi.owner}</span>
          </div>
          <p>${kpi.formula}</p>
          <dl>
            <dt>Baseline</dt><dd>${kpi.baseline}</dd>
            <dt>Target</dt><dd>${kpi.target}</dd>
            <dt>Status</dt><dd>${kpi.instrumentation_status}</dd>
          </dl>
        </section>
      `
    )
    .join("");

  document.querySelector("#stakeholder-updates").innerHTML = data.updates
    .map(
      (update) => `
        <section class="mini-card">
          <div>
            <b>${update.audience}</b>
            <span>${update.date}</span>
          </div>
          <p>${update.message}</p>
          <dl>
            <dt>Decision</dt><dd>${update.decision}</dd>
            <dt>Risk</dt><dd>${update.risk}</dd>
            <dt>Next</dt><dd>${update.next_step}</dd>
          </dl>
        </section>
      `
    )
    .join("");
}

function wireTabs() {
  document.querySelectorAll("[data-view]").forEach((button) => {
    button.addEventListener("click", () => {
      document.querySelectorAll("[data-view]").forEach((tab) => tab.classList.remove("active"));
      document.querySelectorAll(".surface").forEach((surface) => surface.classList.remove("active"));
      button.classList.add("active");
      document.querySelector(`#${button.dataset.view}`).classList.add("active");
    });
  });
}

async function init() {
  const entries = await Promise.all(
    Object.entries(files).map(async ([key, path]) => [key, await loadCsv(path)])
  );
  const data = Object.fromEntries(entries);
  renderMetrics(data);
  renderRoadmap(data);
  renderTransition(data);
  renderPrd(data);
  wireTabs();
}

init().catch((error) => {
  document.body.innerHTML = `<main class="shell"><section class="panel"><h1>Unable to load artifact data</h1><p>${error.message}</p></section></main>`;
});
