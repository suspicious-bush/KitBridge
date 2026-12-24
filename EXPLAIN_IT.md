# Understand your project before submitting

1. **What problem does it solve?** Limited equipment can be allocated so more students can afford a full kit for a trip.
2. **Why isn't this a chatbot?** The product's decision engine is a mathematical optimiser, not a language model. AI assisted development.
3. **What is optimised?** First the number of students within budget, then total savings. One extra affordable kit outweighs all possible savings differences: the objective weight is 230 times the number of students, plus one.
4. **What are the constraints?** Size match, stock availability, at most one item per category per student, each item used once, and existing reservations excluded for overlapping dates.
5. **Why use integer optimisation?** You cannot lend half a helmet. Decisions are yes/no assignments.
6. **What does optimal mean?** Best for the stated model and inputs when the solver certifies it. A time-limited feasible solution may not be optimal. The model may still be unrealistic.
7. **What is the comparison?** Same data, same stock, but different allocation strategies. First come uses student/item order. Other heuristics are included too. This does not prove superiority over every existing system.
8. **What is the fairness limitation?** Helping the largest number can leave the most expensive-to-help students behind. No protected personal attributes or real student data are used.
9. **What is verified?** Six edge checks, nine integration assertions, ten synthetic stress scenarios, twelve independently enumerated small cases and frontend handler unit checks. Browser visuals and the real CSV download still need manual verification.
10. **Where is the code?** optimise.py = optimisation; app.js = scenario generator and comparison strategies; server.py = HTTP and reservations; index.html = interface and interactions.

Practise explaining these without reading. Be honest about which parts you understand and what ChatGPT generated. Replace “we” in your pitch with “I” where appropriate for a solo entry. Do not claim to have built unaided or to have conducted a school pilot.
