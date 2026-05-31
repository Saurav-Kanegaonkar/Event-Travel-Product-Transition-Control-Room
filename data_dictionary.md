# Data Dictionary

## Key Fields

- `priority_score`: Product or launch score used to order attention. Higher means the item should be reviewed sooner.
- `readiness_score`: Launch health score across migration progress, data quality, support friction, conversion, payment complexity, and blockers.
- `risk_score`: Inverse readiness plus blocker and support friction penalties.
- `booking_conversion_rate`: Modeled percentage of qualified booking sessions that complete hotel booking.
- `payment_plan_share`: Modeled share of bookings using flexible payment options.
- `support_tickets_per_100_bookings`: Modeled customer support friction rate.
- `instrumentation_status`: Whether the KPI is measurable now or needs additional event taxonomy work.

## Scoring Notes

Roadmap priority uses reach, impact, confidence, effort, risk reduction, and revenue confidence. Launch priority uses risk, blocker count, data quality gaps, forecast room night impact, and urgency.
