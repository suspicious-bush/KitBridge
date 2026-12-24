# Evidence and limits

## Problem
CPAG's Cost of the School Day toolkit describes how school costs can exclude pupils, and asks schools to examine equipment costs and lending policies. This supports the relevance of the problem. It does not validate KitBridge, our synthetic prices or our allocation policy.
https://cpag.org.uk/education/schools-and-school-staff/cost-school-day-toolkit-scotland/cost-school-day-toolkit-scotland-step-two-involve-school-community

## Existing solutions
Lend Engine already supports inventories, loans, reservations and kits. KitBridge's prototype focuses on the joint decision of which combination of items makes more complete kits affordable. We have not established that this optimisation is unique or superior to commercial products.
https://www.lend-engine.com/

## Reproducible result
Default seed 42, 20 students, 12 items per category: 14 affordable kits versus 11 first come; £2,250 savings vs buying every item at the illustrative retail prices. Savings are not cash earned, avoided carbon, or verified savings for a school.
Stress benchmark: seeds 0–9, 25 students each, 8 + seed modulo 5 items per category. First come 86/250; optimiser 161/250. Difference: 75 cases, or 30 percentage points. Not 37.5 points. These are repeated simulated student cases, not 250 real people.
Read the recorded sensitivity output for 30 shuffled student/item orders per scenario. Shuffling checks whether the comparison relies solely on one first-come ordering. It does not make the sample representative of schools.
Twelve tiny cases compare both objectives with independent exhaustive enumeration. This checks implementation correctness in those cases, not all possible inputs or practical fairness.

## Judging mapping
Creativity: thoughtful allocation objective, with existing systems acknowledged.
Functionality: optimisation, plans, bookings, cancellation and exports. Final browser check still required.
Technical implementation: integer optimisation, stock grouping, transactional conflict checks and reproducible tests.
Impact/theme: school-trip affordability; simulated evidence clearly separated from potential benefit.
Presentation: staged demonstration, readable comparison and limitations.
Each category is 20 points. This is a mapping to the rubric, not an estimated judge score.
https://www.cosmohacks.com/judging.html

Sources checked 24 December 2026. No interviews, user testimonials or school endorsements were obtained.
