# Recording script — target 2:30–2:55
Record your real screen and own voice. Rehearse with a timer; keep the final video between two and three minutes. Use a fresh demo database. This script is a draft to understand and adapt, not a statement that you have already reviewed the code.

**0:00 — Title and division**
“I'm entering the Middle/High School division. This is KitBridge: a tool for allocating school-trip equipment so more students can afford a complete kit.”

**0:15 — Show budgets and inventory**
“Imagine a trip requiring a jacket, trousers and helmet. In this example, buying everything costs £230. The school has some equipment available to borrow, but sizes and budgets differ. Giving it out first come doesn't necessarily help the most students participate. Everything you see here is fictional demonstration data.”

**0:40 — Click Optimise allocation; show comparison**
“KitBridge checks which items fit each student and what their complete kit would cost. It prioritises getting more students within budget, then maximises savings. With exactly the same students and stock, this example reaches 14 out of 20 students, compared with 11 under first come. That's three more affordable kits in this simulation.”

**1:10 — Show a student's plan; reserve equipment**
“Each student gets a borrowing and purchase plan. When I reserve these items, the dates are saved locally. Overlapping reservations are rejected, and the next allocation excludes booked equipment. I can cancel a demo booking, change budgets or borrowing fees, and run the calculation again.”

**1:40 — Show comparison export, student-plan export and test results**
“The backend uses Python, SciPy's integer optimiser and SQLite. The interface uses JavaScript and HTML. Tests check sizes, stock limits and conflicting bookings. Twelve tiny examples matched an independent exhaustive search. In ten larger simulated scenarios, affordable kits rose from 86 to 161 out of 250 cases. Those are simulated results, not evidence of real school impact.”

**2:15 — Limits and AI**
“ChatGPT helped with code, testing and the draft presentation. [Describe your actual contributions in your own words.] The current prototype has no real student data or school pilot. It prioritises the number of affordable kits, which doesn't guarantee fairness for each individual. The next step would be working with a school to validate the assumptions and design appropriate access controls.”
