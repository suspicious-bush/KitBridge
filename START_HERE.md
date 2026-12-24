# Your final steps — KitBridge

## What is finished
The project code, redesigned interface, repeatable synthetic benchmark, mathematical correctness checks, reservation cancellation, two CSV exports, written entry and video script are prepared. The code uses fictional students only. The package does not contain a finished video.

## What you need to do before we can call it submission-ready

### 1. Run the app and check it (about 10–15 minutes once installed)
Follow README.md to install dependencies. Run `python launch.py` using the virtual-environment Python command shown there. It opens the app in your browser. The assistant could test the server and calculation, but its browser could not access the local app. That is a genuine verification gap.

Use a fresh database or cancel any existing demonstration bookings. Then check:
- Optimise: 14/20 affordable kits versus 11/20 first come, with £2,250 savings.
- Open the budget panel, change a number, and rerun. No stale result should remain usable.
- Choose a student with borrowed items; reserve them. The booking appears and survives refresh.
- Cancel a booking; it disappears and the item becomes available again.
- Download both CSVs; open them and check the values match the screen.
- Try reversed dates: an understandable error appears; fixing the dates restores operation.
- Narrow the window and use Tab/Enter: check readable text, visible focus and usable controls.
If something fails, share the exact error or describe the action. Do not tick off untested checks.

### 2. Understand it (about 10–15 minutes)
Read EXPLAIN_IT.md. Explain in your own words: what it optimises; how sizes and existing bookings constrain it; why “optimal” is limited to this model; the fairness limitation; exactly how AI helped. The event requires understanding your work. No extra tester or teammate is required by the published Cosmo rules.

### 3. Record and review (about 15–25 minutes)
Use DEMO.md. Make an actual screen recording, ideally with your voice, lasting 2–3 minutes. State Middle/High School division immediately. Label every benchmark as synthetic. Replace the contribution placeholder with what you actually did. Review for readable text, audible explanation and no personal information. The file does not need music.

### 4. Only then complete the entry
Use your existing accounts where possible. Registration stays paused until the above is done. Devpost needs the public GitHub link and an accessible video link. Join the event Discord and set Middle/High School and your actual country of residence. Resolve any identity/consent questions yourself. Test both links signed out, review the complete draft, then submit before 18 January 2027 at 22:00 UK time. Aim earlier.

## Confidence assessment
- Calculation: good evidence for this model — tests and independent tiny-case verification.
- Reliability: backend and handler tests provide evidence; final real-browser operation remains unverified.
- Impact: a documented problem and plausible approach; no user validation or school pilot. This is the main weakness for winning.
- Originality: complete-kit affordability is the focus; equipment lending itself is established. No claim to be the first.
- Presentation: script and UI are prepared; the actual video is still missing.

After the real-browser checks, your explanation and video pass review, this can be a defensible student prototype submission. That is different from confidence that it will win. There is no evidence supporting a win probability or guaranteed prize.
