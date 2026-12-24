# KitBridge — submission draft

## Inspiration
School activities can require expensive equipment even when usable items are sitting unused. I wanted to explore whether better allocation could make participation more affordable.

## What it does
KitBridge compares allocation strategies, generates personalised borrowing plans and prevents overlapping equipment reservations. Bookings can be cancelled, and both the comparison and student plans can be exported. It prioritises the number of students whose complete kit fits their budget, then maximises savings.

## How it works
Python, SciPy mixed-integer linear programming, SQLite, JavaScript and HTML. The solver groups equivalent stock and enforces category, size and availability constraints. A weighted objective gives affordability priority over savings. A time-limited solution is labelled optimal only when the solver certifies it.

## Results
Ten synthetic scenarios of 25 students each: first-come allocation supported 86 of 250 student-scenarios; optimisation supported 161, an increase of 75 or 30 percentage points (34.4% to 64.4%). All ten solutions were certified optimal in the recorded benchmark. These are simulations, not observed school outcomes. The default scenario supports 14 of 20 versus 11 of 20.

## Limitations and next steps
The prototype is local-only and uses synthetic data. Authentication, real school pilots, safeguarding and independent browser testing remain outstanding. Maximising the number of affordable kits does not guarantee individual fairness.

## AI disclosure
ChatGPT assisted with ideation, code generation, testing and drafting. Before submitting, the entrant must review and understand the code, verify eligibility and AI rules, and describe their own contributions accurately.

## Entrant contribution — personalise before submitting
ChatGPT assisted with the implementation and draft materials. Add the specific decisions, code review, testing and explanations that you actually completed. No external user testing or school deployment has occurred.

## Research and differentiation
CPAG documents school-cost barriers and the importance of equipment access. Lending software already exists; this prototype focuses on allocating combinations of correctly sized items to maximise complete kits within budget. See EVIDENCE.md for sources and limitations.
