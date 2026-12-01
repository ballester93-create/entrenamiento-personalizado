# Plan: tomorrow's session

Runs every day with the `routine plan` routine (`coach/routines.md`) or by hand with `/plan`. Result: a checked `sessions/YYYY-MM-DD.yaml` and its step-by-step HTML guide.

## 1. Read

`goals`, `athlete`, `material`, `tests.json`, `plan` and the sessions of the last 4 weeks with their feedback. `python3 scripts/coach.py check` gives a summary and what's blocking.

## 2. Blockers

- Incomplete profile → `/onboard`.
- Screening with any yes and no medical clearance → don't plan; remind them why.
- No test results → the next session is the test (`type: test`, see `coach/test.md`).
- `next_due` has passed → test on the next available day.

## 3. Choose the day

Tomorrow by default. If they ask for a specific day, that one.

- If tomorrow isn't an available day (`goals.availability.days`): in routine mode, finish without doing anything; by hand, say so and plan the next available day.
- If that day's session already exists (for example, the test prepared by the test routine), don't redo it: check it, build the guide and let them know.
- If there's a test in the next 2 days, the session is easy.

## 4. Block (`plan.yaml`)

If it's empty or finished, create a new one:

- 8 weeks (about 2 months), with an easy week in week 4 (`deload_weeks: [4]`) and a test at the end, matching `next_due`.
- A measurable `goal`, derived from the main goal and the level.
- `week`: spread the available days. The main goal gets at least half of the sessions; the secondary goals, the rest. No two hard sessions in a row.
- `progression`: concrete rules for how much and when things go up.

Move the previous block to `history` with its result and explain the new one in 3–4 plain lines.

## 5. Design the session

1. What's on according to `week`; week of the block = weeks since `start`. Is it an easy week?
2. Adjust with recent feedback (the reps they did are in `feedback.exercises`):

   | Feedback | Next time |
   |---|---|
   | Actual effort ≥ target + 2, or not finished because it was too hard | Repeat or lower by ~10 % |
   | Actual effort ≈ target and finished | Apply the progression rule |
   | Actual effort ≤ target − 2, or reps at the top of the range | Progress a bit more (no more than +10 %) |
   | Pain 4–5 out of 10, or getting worse | Change what causes it and lower the load on that area |
   | Missed session | Carry on where they left off; don't double up |
   | Notes (sleep, stress, travel, mood) | Adjust the amount and the place |

3. Write every exercise for someone who has never done it (`coach/method.md` → "How to talk to the athlete"): plain name, 2–4 steps in `how`, the common mistake in `notes`, an easier version in `alt` and its stick figure: `figure` (the closest movement from `python3 scripts/coach.py figures`) and `muscles` (the ones worked).
4. Apply the rest of `coach/method.md`: warm-up, concrete loads, rests and everything within the available time.
5. Write `why` in 1–2 sentences for the athlete: what's on and why, citing their latest feedback. Each block can have its own `why`.
6. Save it as `sessions/YYYY-MM-DD.yaml` in the format of `templates/session.yaml`.

## 6. Check

`python3 scripts/coach.py check YYYY-MM-DD` until there are no errors. A warning is only accepted if `why` explains it; technical words are replaced or explained.

If you can't run code, go through this by hand:

- [ ] Screening clear, or medical clearance.
- [ ] Available day and duration ≤ minutes per session.
- [ ] The place is in `material.yaml` and all the equipment is there.
- [ ] Nothing from `health.avoid`, and nothing loading an active injury.
- [ ] Every exercise has steps (`how`), how much to do (`reps`, `seconds`, `minutes` or `test`), an easier version if it's demanding, and a stick figure (`figure`, `muscles`).
- [ ] No acronyms or jargon, or they're explained in brackets.
- [ ] There's a warm-up; the effort fits the level, the week and whether it's an easy week.
- [ ] Weights ≤ +10 % over last time (or the next one available).
- [ ] 7-day load ≤ 1.3 × the weekly average of the previous 3 weeks.

## 7. Deliver

- `python3 scripts/coach.py render YYYY-MM-DD` builds `sessions/YYYY-MM-DD.html`, a guide that takes the athlete step by step. If you have an artifact tool, publish it and share the link.
- Final message in 3 lines: what's on, how long it takes and the most important thing of the day. Remind them that later you'll ask how it went (feedback routine) and that they'll answer in that conversation.
- If there's a remote: commit and push to `main`.
