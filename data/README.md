# Data Sources

This artifact uses deterministic synthetic data. It is not real company performance data.

The synthetic structure is modeled on event travel workflows: multi-day festivals and conferences, hotel room blocks, attendee booking funnels, payment plan usage, client migration states, support friction, and launch readiness gates.

- `product_bets.csv`: six roadmap candidates with a RICE-style priority score plus risk and revenue modifiers.
- `launches.csv`: 24 client launch records with migration, readiness, conversion, support, room night, and data quality signals.
- `daily_metrics.csv`: 35 daily observations per launch for readiness, conversion, data quality, blockers, and support friction.
- `backlog_items.csv`: PRD-ready user stories with acceptance criteria, priority, sprint, and dependency.
- `sprint_plan.csv`: scrum ceremonies, capacity, commitments, blockers, and decisions needed.
- `kpi_tree.csv`: product KPI definitions, owners, baselines, targets, and instrumentation status.
- `stakeholder_updates.csv`: stakeholder-ready product status messages and decisions.
