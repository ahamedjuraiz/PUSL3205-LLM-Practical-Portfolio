# Supplemental LLM-assisted design review — 30 November 2026

This is a new retrospective design review carried out during the portfolio audit using the supplied EcoReward presentation. The assistant formulated the following review prompt and produced the response below. It is not a transcript of the original group brainstorm, evidence of an implemented product, or a claim of new group participation.

## Review prompt

Using EcoReward's existing student-ID scanning, verified low-plastic actions and fixed EcoPoints rules, compare three affordable verification approaches for a campus pilot. Recommend the simplest approach; identify a privacy safeguard, a misuse safeguard and a measurable success criterion. Keep AI out of points decisions.

## Assistant-generated design review

| Verification approach | Benefit | Limitation |
|---|---|---|
| Checkout staff selects a verified reusable action after ID scan | Uses the existing checkout interaction and gives immediate feedback | Requires a consistent staff process and small checkout time allowance |
| Student self-report with an occasional audit | Very low infrastructure cost | Easy to claim actions that did not happen; contradicts the original verified-action principle unless supplemented |
| Camera or automated object detection | Could reduce manual work later | Requires data protection assessment, reliable detection and extra hardware; false detections can misaward points |

Recommended pilot: staff-confirmed checkout actions with an explicit action code and a unique transaction ID. The deterministic rules award points once per validated transaction. Keep student identifier access restricted, store only the minimum activity fields, and avoid camera imagery in the initial pilot. An Eco Assistant can explain the confirmed points record and propose a tip, but must not invent a reward or change balances.

Suggested evaluation: compare the proportion of eligible purchases using reusable alternatives before and during a small pilot, and record duplicate/rejected transactions and checkout delay. Avoid treating mock-up values or total points as measured plastic waste reductions. No pilot has been run.

## Decision boundary

This review adds a concrete follow-up example of LLM-assisted product development. The original product concept, slides and presentation remain unchanged. Student acceptance of these recommendations, original prompts and actual group contributions remain unconfirmed.
