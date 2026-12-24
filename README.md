# KitBridge
A local prototype that allocates limited school-trip equipment to make more complete kits affordable.

## Start on Windows
Install Python 3 (tested with the versions recorded in requirements.txt for its packages) and Node.js. Open a terminal in this extracted folder:

```powershell
py -m venv .venv
.venv\Scripts\python -m pip install -r requirements.txt
.venv\Scripts\python launch.py
```
Open http://127.0.0.1:5000 in your browser. Keep the terminal open. Ctrl+C stops it.
On macOS/Linux use `python3 -m venv .venv`, `.venv/bin/python -m pip install -r requirements.txt`, then `.venv/bin/python launch.py`.

## What to try
Click Optimise allocation. On a fresh database, 14/20 fictional students are within budget, versus 11/20 for first come. Select a student, inspect their borrowing/purchase plan, reserve their equipment, then optimise remaining stock. Change budgets or loan fees and rerun. Download the CSV comparison.
Reservations persist across restarts. For another clean run, stop the server and rename reservations.sqlite to a backup filename before restarting. This discards no file and creates a fresh demo database.

## Model
Each student needs a jacket (£100), trousers (£80) and helmet (£50). These are illustrative prices. Items must match size. Each item can go to at most one student, and each student can borrow at most one item per category. Borrowing fees reduce the saving. The optimisation first maximises complete kits within budget, then total savings. It has a 20-second time limit; the UI distinguishes a certified optimum from a feasible result.

## Verification
Run `python edge_tests.py`, `python test_v4.py`, `python stress.py`, `python verify_objective.py`, and `node frontend_test.js` using your environment's Python command. Results are saved alongside the scripts. The last test uses a simulated DOM: it does not verify browser rendering or actual downloads.
Ten seeded scenarios each have 25 fictional students: first come reaches 86/250 affordable kits; the optimiser reaches 161/250. This is a 30 percentage-point difference, not a measured school outcome. All ten were certified optimal. Twelve tiny cases additionally matched independent exhaustive enumeration for both optimisation objectives.

## Scope and limitations
Local-only, synthetic data only. No login, live school inventory, return workflow, or user research. Do not expose the server to the public internet. Maximising affordable kits can favour students who are cheaper to help; it is not a guarantee of individual fairness. Reservations track equipment and dates, not named borrowers. Reloading resets edited budgets/fees; reservations persist. All dates use inclusive overlap checks. One size per student is a simplifying assumption.

Browser testing remains blocked in the assistant environment: the cloud browser cannot reach this local server. The final real-browser checklist is in NEXT_STEPS.md. The source repository is https://github.com/suspicious-bush/KitBridge. No finished video or Devpost entry has been completed.

## AI disclosure
ChatGPT assisted with ideation, code, testing and writing. The entrant must understand the implementation and accurately describe their own work before submission. See EXPLAIN_IT.md and SUBMISSION.md.

## Polished release
Start with START_HERE.md. New: staged interface, collapsible inputs, explicit budget shortfalls, student-plan CSV and individual booking cancellation. Read EVIDENCE.md for research and benchmark limitations. Run `python release_test.py` for the HTTP booking lifecycle and `python order_sensitivity.py` for shuffled first-come comparisons.
