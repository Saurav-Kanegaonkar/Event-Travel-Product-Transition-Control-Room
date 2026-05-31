# Event Travel Product Transition Control Room

This portfolio artifact is a Product Manager operating pack for an event travel technology platform. It focuses on the problem of owning a product area while moving legacy clients to a newer workflow, launching new event travel experiences, keeping engineering unblocked, and making roadmap trade-offs visible to stakeholders.

The artifact is not a generic dashboard. It is a PRD and roadmap control room that shows how a PM would define product bets, prioritize work, manage launch risk, run scrum ceremonies, and track the KPIs that matter for event travel booking.

## What This Demonstrates

- Roadmap ownership across attendee booking, hotel operations, client transition, payments, reporting, and international readiness.
- Discovery and feature definition through PRD-ready user stories, acceptance criteria, dependencies, and stakeholder decisions.
- Agile execution with sprint capacity, blocker tracking, ceremony planning, and next actions for launch risk.
- Data-driven prioritization through a transparent scoring model for product bets and client launch readiness.
- KPI discipline through metric definitions, baselines, targets, ownership, and instrumentation gaps.

## Screenshots

![Roadmap prioritization surface](docs/images/roadmap-prioritization.png)

Caption: Roadmap prioritization surface showing product bets ranked by reach, impact, confidence, effort, risk reduction, and revenue confidence. It makes the PM trade-off explicit before capacity is committed.

![Transition readiness surface](docs/images/transition-readiness.png)

Caption: Transition readiness surface ranking client launches by risk, blockers, data quality, support friction, urgency, and business impact. It turns legacy migration work into a sprint-ready operating queue.

![PRD and KPI surface](docs/images/prd-kpi-pack.png)

Caption: PRD and KPI surface connecting user stories, acceptance criteria, metric ownership, instrumentation status, stakeholder updates, and next decisions.

## Data

This project uses deterministic synthetic data. It is not real company data and does not claim to represent actual performance.

The data is modeled on event travel workflows:

- Multi-day festivals, conferences, sporting events, and food festivals.
- Hotel room blocks, room night forecasts, cutoff risk, and partner feed quality.
- Attendee booking conversion, flexible payment usage, support friction, and package selection.
- Legacy client migration states across spreadsheets, email workflows, legacy portals, manual feeds, and mixed booking links.
- Product backlog, sprint capacity, stakeholder updates, KPI ownership, and instrumentation gaps.

Generated datasets:

- `data/product_bets.csv`: roadmap candidates with reach, impact, confidence, effort, risk reduction, revenue confidence, priority score, PM decision, and trade-off.
- `data/launches.csv`: 24 modeled client launches with readiness, risk, blockers, conversion, room nights, payment share, support friction, and data quality.
- `data/daily_metrics.csv`: 35 daily observations per launch for trend and readiness checks.
- `data/backlog_items.csv`: PRD-ready stories with acceptance criteria, priority, sprint, status, points, and dependency.
- `data/sprint_plan.csv`: scrum ceremonies, capacity, blocked work, decisions needed, and stakeholders.
- `data/kpi_tree.csv`: KPI formulas, owners, baselines, targets, and instrumentation status.
- `data/stakeholder_updates.csv`: stakeholder-ready status messages, decisions, risks, and next steps.

The generation logic is in `scripts/score_operating_data.py`. It uses fixed formulas and deterministic patterns so the artifact can be regenerated and defended.

## Scoring Model

Roadmap priority combines reach, impact, confidence, effort, launch-risk reduction, and revenue confidence. This helps separate attractive ideas from buildable bets that reduce operational risk.

Launch priority combines readiness, blocker count, data quality gaps, support friction, forecast room nights, and launch urgency. This helps the PM decide which client transitions need escalation before go-live.

## How To Run

```bash
npm run analyze
python3 -m http.server 4173
```

Open `http://127.0.0.1:4173`.

If port `4173` is busy, use another port:

```bash
python3 -m http.server 48173
```

## Scope

This artifact shows a realistic PM operating approach for an event travel product area. It includes synthetic data, a prioritization model, launch readiness logic, PRD-ready requirements, KPI definitions, and stakeholder updates.

It does not integrate with production systems, create real bookings, expose real customer data, or represent actual company performance.
