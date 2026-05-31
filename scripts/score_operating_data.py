import csv
import math
from datetime import date, timedelta
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data"
ANALYSIS = ROOT / "analysis"
OUTPUTS = ANALYSIS / "outputs"


def write_csv(path, rows):
    path.parent.mkdir(parents=True, exist_ok=True)
    if not rows:
        return
    with path.open("w", newline="") as file:
        writer = csv.DictWriter(file, fieldnames=list(rows[0].keys()), lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)


def clamp(value, low, high):
    return max(low, min(high, value))


product_bets = [
    {
        "bet_id": "BET-101",
        "product_area": "Attendee booking",
        "initiative": "Guided hotel package builder",
        "objective": "Increase booking conversion for attendees comparing hotel, ticket, and add-on bundles.",
        "persona": "Event attendee",
        "reach": 84,
        "impact": 4.6,
        "confidence": 0.78,
        "effort_weeks": 7,
        "risk_reduction": 12,
        "revenue_confidence": 18,
        "decision": "Commit to discovery",
        "tradeoff": "Delays low-volume city guide updates by one sprint.",
        "prd_section": "Problem, success metrics, package selection user stories",
    },
    {
        "bet_id": "BET-102",
        "product_area": "Client transition",
        "initiative": "Legacy account migration cockpit",
        "objective": "Give product, support, and client teams one view of migration blockers before launch.",
        "persona": "Client success manager",
        "reach": 68,
        "impact": 4.9,
        "confidence": 0.84,
        "effort_weeks": 5,
        "risk_reduction": 24,
        "revenue_confidence": 10,
        "decision": "Build next",
        "tradeoff": "Requires pausing two admin polish tickets.",
        "prd_section": "Migration states, blocker taxonomy, stakeholder alerting",
    },
    {
        "bet_id": "BET-103",
        "product_area": "Hotel operations",
        "initiative": "Room block cutoff warning system",
        "objective": "Surface cutoff, attrition, and pickup risks before they become escalations.",
        "persona": "Hotel partner manager",
        "reach": 59,
        "impact": 4.4,
        "confidence": 0.81,
        "effort_weeks": 4,
        "risk_reduction": 21,
        "revenue_confidence": 8,
        "decision": "Build next",
        "tradeoff": "Narrows reporting scope to high-risk events first.",
        "prd_section": "Alert logic, acceptance criteria, data dependencies",
    },
    {
        "bet_id": "BET-104",
        "product_area": "Payments",
        "initiative": "Payment plan eligibility rules",
        "objective": "Reduce failed checkout and support contacts for flexible payment shoppers.",
        "persona": "Event attendee",
        "reach": 73,
        "impact": 3.9,
        "confidence": 0.72,
        "effort_weeks": 6,
        "risk_reduction": 10,
        "revenue_confidence": 16,
        "decision": "Discovery queued",
        "tradeoff": "Needs finance review before engineering commitment.",
        "prd_section": "Eligibility matrix, checkout states, KPI instrumentation",
    },
    {
        "bet_id": "BET-105",
        "product_area": "Internationalization",
        "initiative": "Currency and language readiness gate",
        "objective": "Prevent international event launches with incomplete localization or payment coverage.",
        "persona": "Launch manager",
        "reach": 46,
        "impact": 4.2,
        "confidence": 0.74,
        "effort_weeks": 5,
        "risk_reduction": 18,
        "revenue_confidence": 7,
        "decision": "Sequence after migration cockpit",
        "tradeoff": "Market expansion depends on current launch calendar.",
        "prd_section": "Readiness gate, supported market matrix, exception process",
    },
    {
        "bet_id": "BET-106",
        "product_area": "Reporting",
        "initiative": "Organizer revenue share dashboard",
        "objective": "Help event clients connect bookings, extras, and commission outcomes.",
        "persona": "Event organizer",
        "reach": 62,
        "impact": 3.7,
        "confidence": 0.76,
        "effort_weeks": 4,
        "risk_reduction": 9,
        "revenue_confidence": 15,
        "decision": "Design partner review",
        "tradeoff": "May reuse manual exports during first pilot.",
        "prd_section": "Metric definitions, export needs, client-facing copy",
    },
]

for row in product_bets:
    row["priority_score"] = round(
        ((row["reach"] * row["impact"] * row["confidence"]) / row["effort_weeks"])
        + row["risk_reduction"]
        + row["revenue_confidence"],
        1,
    )


segments = ["Enterprise festival", "Conference", "Sports event", "Food festival", "Agency managed"]
markets = ["Austin", "Chicago", "Miami", "Las Vegas", "Toronto", "Mexico City", "Nashville", "Los Angeles"]
legacy_states = ["Spreadsheet plus email", "Legacy portal", "Manual hotel partner feed", "Mixed booking links"]
stages = ["Discovery", "Build", "QA", "Pilot", "Launch ready"]
owners = ["Product", "Engineering", "Design", "Client success", "Hotel operations"]
event_types = ["Music festival", "Conference", "Sporting event", "Food festival"]

launches = []
start = date(2026, 7, 14)
for idx in range(1, 25):
    tier_weight = [1.15, 1.0, 0.9, 0.8][idx % 4]
    event_type = event_types[idx % len(event_types)]
    market = markets[idx % len(markets)]
    days_out = 28 + idx * 5
    hotel_blocks = 5 + (idx % 8) + (idx // 7)
    room_nights = int((hotel_blocks * 520 + (idx % 5) * 180) * tier_weight)
    conversion = round(clamp(5.8 + math.sin(idx / 2) * 1.4 + (idx % 3) * 0.35, 3.9, 9.6), 1)
    payment_share = round(clamp(18 + (idx % 6) * 4 + math.cos(idx) * 2, 12, 43), 1)
    support_rate = round(clamp(2.1 + (idx % 5) * 0.7 + (0.8 if idx % 7 == 0 else 0), 1.2, 6.4), 1)
    data_quality = round(clamp(92 - (idx % 7) * 3.8 - (5 if idx in [6, 13, 19] else 0), 61, 96), 1)
    blocker_count = (idx % 4) + (1 if data_quality < 78 else 0) + (1 if support_rate > 4.8 else 0)
    migration_progress = clamp(42 + idx * 2 + (idx % 5) * 4 - blocker_count * 3, 35, 96)
    readiness = round(
        clamp(
            migration_progress * 0.38
            + data_quality * 0.27
            + (100 - support_rate * 10) * 0.15
            + conversion * 2.1
            + (100 - payment_share) * 0.05
            - blocker_count * 4,
            28,
            96,
        ),
        1,
    )
    risk_score = round(clamp(100 - readiness + blocker_count * 4 + support_rate * 1.6, 12, 88), 1)
    launches.append(
        {
            "launch_id": f"LCH-{idx:03d}",
            "event_name": f"{market} {event_type} launch {idx:02d}",
            "client_segment": segments[idx % len(segments)],
            "market": market,
            "event_type": event_type,
            "event_date": (start + timedelta(days=days_out)).isoformat(),
            "target_go_live": (start + timedelta(days=days_out - 39)).isoformat(),
            "legacy_state": legacy_states[idx % len(legacy_states)],
            "migration_status": f"{migration_progress}%",
            "launch_stage": stages[idx % len(stages)],
            "readiness_score": readiness,
            "risk_score": risk_score,
            "blockers": blocker_count,
            "owner": owners[idx % len(owners)],
            "next_scrum_action": [
                "Confirm metric definition with client success",
                "Resolve hotel feed mapping before QA",
                "Run booking flow acceptance test",
                "Lock stakeholder launch notes",
                "Review payment plan exceptions",
            ][idx % 5],
            "hotel_blocks": hotel_blocks,
            "room_nights_forecast": room_nights,
            "booking_conversion_rate": conversion,
            "payment_plan_share": payment_share,
            "support_tickets_per_100_bookings": support_rate,
            "data_quality_score": data_quality,
        }
    )


daily_metrics = []
for launch in launches:
    base_date = date.fromisoformat(launch["target_go_live"]) - timedelta(days=21)
    for day in range(35):
        phase = day / 34
        readiness = clamp(float(launch["readiness_score"]) - 8 + phase * 14 + math.sin(day / 3) * 1.5, 20, 99)
        conversion = clamp(float(launch["booking_conversion_rate"]) + math.sin(day / 4) * 0.4 + phase * 0.5, 2.5, 12)
        data_quality = clamp(float(launch["data_quality_score"]) - 3 + phase * 5 + math.cos(day / 5), 55, 99)
        daily_metrics.append(
            {
                "date": (base_date + timedelta(days=day)).isoformat(),
                "launch_id": launch["launch_id"],
                "readiness_score": round(readiness, 1),
                "booking_conversion_rate": round(conversion, 1),
                "data_quality_score": round(data_quality, 1),
                "open_blockers": max(0, int(launch["blockers"]) - day // 11),
                "support_tickets_per_100_bookings": round(
                    clamp(float(launch["support_tickets_per_100_bookings"]) - phase * 0.9, 0.8, 6.5), 1
                ),
            }
        )


backlog_items = [
    {
        "item_id": "PM-201",
        "initiative": "Legacy account migration cockpit",
        "user_story": "As a client success manager, I need one migration state per event so that launch risks do not hide across email, spreadsheets, and partner feeds.",
        "acceptance_criteria": "Shows migration state, owner, blocker type, due date, and last stakeholder note for every launch.",
        "priority": "P0",
        "sprint": "Sprint 1",
        "status": "Ready for build",
        "points": 8,
        "dependency": "Source mapping from support queue",
    },
    {
        "item_id": "PM-202",
        "initiative": "Room block cutoff warning system",
        "user_story": "As a hotel operations lead, I need cutoff warnings before pickup risk spikes so that partner outreach happens early.",
        "acceptance_criteria": "Flags blocks within 14 days of cutoff with low pickup, unresolved mapping, or missing escalation owner.",
        "priority": "P0",
        "sprint": "Sprint 1",
        "status": "Ready for build",
        "points": 5,
        "dependency": "Hotel block feed freshness",
    },
    {
        "item_id": "PM-203",
        "initiative": "Guided hotel package builder",
        "user_story": "As an attendee, I need packages sorted by fit, location, and payment flexibility so that I can book with less comparison friction.",
        "acceptance_criteria": "Ranks packages by distance, rate, refund rules, payment eligibility, and event relevance.",
        "priority": "P1",
        "sprint": "Sprint 2",
        "status": "Discovery",
        "points": 13,
        "dependency": "Design prototype",
    },
    {
        "item_id": "PM-204",
        "initiative": "Payment plan eligibility rules",
        "user_story": "As an attendee using flexible payments, I need clear eligibility and failure messaging so that checkout errors are actionable.",
        "acceptance_criteria": "Displays eligibility before checkout and logs decline reason, recovery path, and abandonment event.",
        "priority": "P1",
        "sprint": "Sprint 2",
        "status": "Finance review",
        "points": 8,
        "dependency": "Policy approval",
    },
    {
        "item_id": "PM-205",
        "initiative": "Organizer revenue share dashboard",
        "user_story": "As an event organizer, I need booking and extras performance by package so that I can understand travel revenue drivers.",
        "acceptance_criteria": "Reports room nights, package attach rate, extras revenue, commission estimate, and export timestamp.",
        "priority": "P2",
        "sprint": "Sprint 3",
        "status": "Design partner review",
        "points": 5,
        "dependency": "Metric definition signoff",
    },
]


sprint_plan = [
    {
        "sprint": "Sprint 1",
        "ceremony": "Backlog refinement",
        "squad": "Product, engineering, design",
        "capacity_points": 26,
        "committed_points": 21,
        "blocked_points": 3,
        "top_backlog_item": "Legacy account migration cockpit",
        "decision_needed": "Approve migration state taxonomy",
        "stakeholder": "Client success",
    },
    {
        "sprint": "Sprint 1",
        "ceremony": "Daily scrum",
        "squad": "Engineering, QA",
        "capacity_points": 26,
        "committed_points": 21,
        "blocked_points": 3,
        "top_backlog_item": "Room block cutoff warning system",
        "decision_needed": "Confirm hotel feed freshness threshold",
        "stakeholder": "Hotel operations",
    },
    {
        "sprint": "Sprint 2",
        "ceremony": "Sprint planning",
        "squad": "Product, design, analytics",
        "capacity_points": 24,
        "committed_points": 21,
        "blocked_points": 5,
        "top_backlog_item": "Guided hotel package builder",
        "decision_needed": "Select package ranking pilot event",
        "stakeholder": "Growth",
    },
    {
        "sprint": "Sprint 2",
        "ceremony": "Stakeholder review",
        "squad": "Product, finance, support",
        "capacity_points": 24,
        "committed_points": 21,
        "blocked_points": 5,
        "top_backlog_item": "Payment plan eligibility rules",
        "decision_needed": "Approve decline reason copy",
        "stakeholder": "Finance",
    },
]


kpi_tree = [
    {
        "kpi": "Qualified booking conversion",
        "level": "North star input",
        "formula": "Completed hotel bookings divided by qualified booking sessions",
        "owner": "Product",
        "baseline": "6.4%",
        "target": "7.5%",
        "instrumentation_status": "Event taxonomy ready",
    },
    {
        "kpi": "Migration readiness",
        "level": "Launch health",
        "formula": "Weighted score across data quality, blocker closure, QA pass, and owner assignment",
        "owner": "Product operations",
        "baseline": "73",
        "target": "85",
        "instrumentation_status": "Modeled in this artifact",
    },
    {
        "kpi": "Support friction",
        "level": "Customer experience",
        "formula": "Support tickets per 100 bookings by event and product area",
        "owner": "Support",
        "baseline": "3.8",
        "target": "2.6",
        "instrumentation_status": "Needs tagged contact reasons",
    },
    {
        "kpi": "Room night forecast attainment",
        "level": "Business outcome",
        "formula": "Booked room nights divided by forecast room nights",
        "owner": "Hotel operations",
        "baseline": "81%",
        "target": "92%",
        "instrumentation_status": "Available after feed freshness gate",
    },
    {
        "kpi": "Payment plan recovery",
        "level": "Checkout health",
        "formula": "Recovered payment plan sessions divided by failed payment plan sessions",
        "owner": "Payments",
        "baseline": "18%",
        "target": "28%",
        "instrumentation_status": "Requires checkout reason code",
    },
]


stakeholder_updates = [
    {
        "date": "2026-05-31",
        "audience": "Executive review",
        "message": "Migration cockpit and cutoff warnings are the highest-confidence next builds because they reduce launch risk and unblock client-facing communication.",
        "decision": "Approve Sprint 1 scope",
        "risk": "Metric definitions must be locked before launch readiness is client visible.",
        "next_step": "Product to publish blocker taxonomy and KPI definitions.",
    },
    {
        "date": "2026-06-03",
        "audience": "Client success",
        "message": "High-risk legacy accounts need a single owner and one next action before go-live review.",
        "decision": "Escalate launches below 70 readiness",
        "risk": "Support contacts may rise if migration copy is unclear.",
        "next_step": "Review migration state labels with support leads.",
    },
    {
        "date": "2026-06-07",
        "audience": "Engineering and design",
        "message": "Backlog is sequenced around P0 operational risk before attendee package discovery.",
        "decision": "Hold P1 package builder until first P0 acceptance test passes",
        "risk": "Design prototype may outrun validated data dependencies.",
        "next_step": "QA to run readiness gate on three pilot launches.",
    },
]


priority_queue = []
for launch in launches:
    business_impact = float(launch["room_nights_forecast"]) / 100
    launch_urgency = max(0, 70 - (date.fromisoformat(launch["event_date"]) - date(2026, 5, 31)).days) * 0.7
    score = (
        float(launch["risk_score"]) * 0.48
        + int(launch["blockers"]) * 6.5
        + (100 - float(launch["data_quality_score"])) * 0.32
        + business_impact * 0.18
        + launch_urgency
    )
    priority_queue.append(
        {
            "launch_id": launch["launch_id"],
            "event_name": launch["event_name"],
            "client_segment": launch["client_segment"],
            "priority_score": round(score, 1),
            "readiness_score": launch["readiness_score"],
            "risk_score": launch["risk_score"],
            "blockers": launch["blockers"],
            "owner": launch["owner"],
            "next_scrum_action": launch["next_scrum_action"],
            "decision": "Escalate" if score >= 62 else "Watch" if score >= 48 else "Monitor",
        }
    )

priority_queue = sorted(priority_queue, key=lambda row: row["priority_score"], reverse=True)
roadmap_decisions = sorted(product_bets, key=lambda row: row["priority_score"], reverse=True)


write_csv(DATA / "product_bets.csv", product_bets)
write_csv(DATA / "launches.csv", launches)
write_csv(DATA / "daily_metrics.csv", daily_metrics)
write_csv(DATA / "backlog_items.csv", backlog_items)
write_csv(DATA / "sprint_plan.csv", sprint_plan)
write_csv(DATA / "kpi_tree.csv", kpi_tree)
write_csv(DATA / "stakeholder_updates.csv", stakeholder_updates)
write_csv(OUTPUTS / "priority_queue.csv", priority_queue)
write_csv(OUTPUTS / "roadmap_decisions.csv", roadmap_decisions)

top_launch = priority_queue[0]
top_bet = roadmap_decisions[0]

(ANALYSIS / "executive_findings.md").write_text(
    "\n".join(
        [
            "# Executive Findings",
            "",
            "## What I analyzed",
            "",
            "I modeled an event travel product area with 24 client launches, 6 roadmap bets, 5 PRD-ready backlog items, 840 daily health observations, a sprint operating plan, and a KPI tree.",
            "",
            "## Findings",
            "",
            f"- The highest-priority launch is {top_launch['launch_id']} with a priority score of {top_launch['priority_score']}.",
            f"- The top roadmap bet is {top_bet['initiative']} with a priority score of {top_bet['priority_score']}.",
            "- P0 work is concentrated around migration visibility, hotel block cutoff risk, and KPI definition readiness.",
            "- The artifact is designed to support product trade-off conversations, not just report historical metrics.",
            "",
            "## Recommendation",
            "",
            "Commit the first sprint to migration visibility and room block cutoff warnings, then use the KPI tree to decide whether attendee package discovery is ready for build.",
            "",
        ]
    )
)

(ANALYSIS / "analysis_plan.md").write_text(
    "\n".join(
        [
            "# Analysis Plan",
            "",
            "1. Create a synthetic but workflow-shaped launch portfolio for event travel products.",
            "2. Score product bets with reach, impact, confidence, effort, risk reduction, and revenue confidence.",
            "3. Score launch readiness with migration progress, data quality, blocker count, support friction, conversion, and payment plan complexity.",
            "4. Translate the highest-risk launches into scrum actions and stakeholder decisions.",
            "5. Document KPI definitions and instrumentation gaps so the candidate can defend the product approach in an interview.",
            "",
        ]
    )
)

(ANALYSIS / "sql_checks.sql").write_text(
    "\n".join(
        [
            "-- Example checks for a warehouse implementation of this artifact.",
            "",
            "select launch_id, count(*) as daily_rows",
            "from daily_metrics",
            "group by launch_id",
            "having count(*) != 35;",
            "",
            "select launch_id, readiness_score, data_quality_score",
            "from launches",
            "where readiness_score < 70 and data_quality_score < 80;",
            "",
            "select bet_id, initiative, priority_score",
            "from product_bets",
            "order by priority_score desc;",
            "",
        ]
    )
)

(DATA / "README.md").write_text(
    "\n".join(
        [
            "# Data Sources",
            "",
            "This artifact uses deterministic synthetic data. It is not real company performance data.",
            "",
            "The synthetic structure is modeled on event travel workflows: multi-day festivals and conferences, hotel room blocks, attendee booking funnels, payment plan usage, client migration states, support friction, and launch readiness gates.",
            "",
            "- `product_bets.csv`: six roadmap candidates with a RICE-style priority score plus risk and revenue modifiers.",
            "- `launches.csv`: 24 client launch records with migration, readiness, conversion, support, room night, and data quality signals.",
            "- `daily_metrics.csv`: 35 daily observations per launch for readiness, conversion, data quality, blockers, and support friction.",
            "- `backlog_items.csv`: PRD-ready user stories with acceptance criteria, priority, sprint, and dependency.",
            "- `sprint_plan.csv`: scrum ceremonies, capacity, commitments, blockers, and decisions needed.",
            "- `kpi_tree.csv`: product KPI definitions, owners, baselines, targets, and instrumentation status.",
            "- `stakeholder_updates.csv`: stakeholder-ready product status messages and decisions.",
            "",
        ]
    )
)

(ROOT / "data_dictionary.md").write_text(
    "\n".join(
        [
            "# Data Dictionary",
            "",
            "## Key Fields",
            "",
            "- `priority_score`: Product or launch score used to order attention. Higher means the item should be reviewed sooner.",
            "- `readiness_score`: Launch health score across migration progress, data quality, support friction, conversion, payment complexity, and blockers.",
            "- `risk_score`: Inverse readiness plus blocker and support friction penalties.",
            "- `booking_conversion_rate`: Modeled percentage of qualified booking sessions that complete hotel booking.",
            "- `payment_plan_share`: Modeled share of bookings using flexible payment options.",
            "- `support_tickets_per_100_bookings`: Modeled customer support friction rate.",
            "- `instrumentation_status`: Whether the KPI is measurable now or needs additional event taxonomy work.",
            "",
            "## Scoring Notes",
            "",
            "Roadmap priority uses reach, impact, confidence, effort, risk reduction, and revenue confidence. Launch priority uses risk, blocker count, data quality gaps, forecast room night impact, and urgency.",
            "",
        ]
    )
)

(ROOT / "STATUS.md").write_text(
    "\n".join(
        [
            "# Status",
            "",
            "- Status: upgraded through the Portfolio Artifact Upgrade Workflow.",
            "- Artifact type: Product Transition PRD and Roadmap Control Room.",
            "- Data: deterministic synthetic data, documented in `data/README.md` and `data_dictionary.md`.",
            "- Public README uses company-domain language and does not name the target company.",
            "",
        ]
    )
)

print("Generated product transition artifact data.")
print(f"Top launch: {top_launch['launch_id']} priority_score={top_launch['priority_score']}")
print(f"Top roadmap bet: {top_bet['initiative']} priority_score={top_bet['priority_score']}")
