# Tests

They set the starting level and measure progress every 8 weeks (about 2 months), at the end of each block. Every result is saved in `tests.json`, one after another, to see how things change.

## 0. Routine mode (`routine test`, every week)

- Only act if `tests.json` has no results or `next_due` falls within the next 7 days. Otherwise, finish without a message.
- If a test session is already prepared for the coming days, do nothing.
- Choose the day: the first available day from tomorrow and from `next_due`.
- If there's no battery, choose it (step 1). Write that day's test session (step 3), check it and build the guide.
- Let them know in 2–3 lines: which day the test is, that they should arrive rested and what they need to have at hand.
- The results arrive that day through the feedback routine, which adds them to `tests.json`.

## 1. Choose the battery

3–5 tests, 40 minutes at most, with their equipment and safe for their limitations. Always the same ones, so they can be compared: 1 endurance, 1–3 strength, and resting heart rate if they have a watch or know how to take it.

| Profile or goal | Endurance | Strength |
|---|---|---|
| Sedentary, > 65 or back pain | 12 min walking + resting heart rate | Chair stands 30 s, wall or knee push-ups, plank if it doesn't hurt |
| Running | 12 min (walking, jogging or running) + resting heart rate | Push-ups, chair stands 30 s or plank |
| A bike that measures power | Bike power + resting heart rate | Plank, push-ups |
| Park or gym bars, with some experience | Resting heart rate (+ 12 min or bike power if there's an endurance goal) | Pull-ups, push-ups, plank; max weight in 2–3 exercises if they use weights |
| Losing weight | 12 min + resting heart rate | Push-ups, chair stands 30 s, plank; + weight and waist |
| Strength at home, beginner | Resting heart rate | Push-ups, chair stands 30 s, plank |

Save the ids in `battery` and the reason in `reason`.

## 2. Catalogue

The id is the key in `tests.json` and has the unit in its name. The numbered steps go into `how` as written, so the athlete can follow them knowing nothing. The notes are for you.

**Resting heart rate · `resting_hr_bpm` · beats per minute**
1. When you wake up, before getting up, stay lying down for a minute.
2. Check your pulse on your watch, or put two fingers on your wrist (thumb side) and count the beats for 60 seconds.
3. Do it 3 mornings in a row and write down the average.

Notes: it drops as fitness improves. On any given day, 7 or more above their average means tiredness or illness.

**12 minutes · `cooper_m` · meters**
1. Warm up for 10 minutes walking and jogging gently.
2. On a flat, measured route (a track, a circuit, or with your phone or watch measuring), cover as much distance as you can in 12 minutes, walking briskly, jogging or mixing both.
3. Write down the meters.

Notes: in the session, `minutes: 12`. Effort 8–9: only with a clear screening. Note in `notes` whether it was walking, jogging or mixed.

**Bike power · `ftp_w` · watts** (only with a bike or smart trainer that measures power)
1. Open the ramp test (or the 20-minute test) in your trainer's or bike computer's app.
2. Follow the app: it starts easy and keeps going up. Pedal until you can't keep the pace.
3. Write down the FTP value (the power you could hold for an hour) that the app gives you.

Notes: without an app, FTP ≈ 75 % of the best minute of a ramp, or 95 % of the average of 20 minutes flat out.

**Push-ups · `pushups`, `pushups_knees`, `pushups_wall` · reps**
1. Hands slightly wider than your shoulders and body straight from head to feet (or with your knees down, or with your hands on a wall).
2. Lower until your chest is a fist away from the floor (or the wall) and push back up.
3. Do as many as you can in a row, done well, without stopping for more than 2 seconds.

Notes: use the hardest version that lets them do at least 5.

**Pull-ups · `pull_ups` · reps**
1. Hang from the bar with your palms facing forward, hands shoulder-width apart and arms straight.
2. Pull until your chin passes the bar, without swinging or kicking.
3. Lower until your arms are fully straight. Count every one you get like that, in a row.

Notes: if they can't do any, use `dead_hang_s`: seconds hanging with straight arms (`stopwatch: true`).

**Chair stands 30 seconds · `chair_stand_30s` · reps**
1. Put a chair against a wall and sit with your arms crossed over your chest.
2. When the countdown starts, stand all the way up and sit back down, as many times as you can.
3. Write down how many times you stood up.

Notes: in the session, `seconds: 30`. Below 12 in people over 60, leg strength is the priority.

**Plank · `plank_s` · seconds**
1. Rest on your forearms and toes; body straight like a board.
2. Start the stopwatch and hold, squeezing your abs.
3. Stop when your hips drop or rise, or if your back bothers you. 2 minutes at most.

Notes: in the session, `stopwatch: true`; the guide saves the seconds when they tap Stop.

**Estimated max weight · `rm1_<exercise>_kg` · kg** (e.g. `rm1_squat_kg`; only with experience with weights and no pain)
1. Warm up with 2–3 light sets of the exercise.
2. Go up in weight until you reach one you can only lift 3–6 times with good form.
3. Write down the weight and the reps.

Notes: max weight ≈ weight × (1 + reps / 30). Save the calculated result.

**Weight and waist · `weight_kg`, `waist_cm`** (only if the goal is about weight)
1. Weight: 3 mornings in a row, before eating and after going to the toilet. Write down the average.
2. Waist: tape measure at the level of your belly button, after breathing out.

## 3. Test day

- It replaces a session. They should arrive rested: nothing hard in the 48 h before.
- Order: 10 min warm-up → strength (3 min rest between tests) → endurance last, or on another day.
- It's a `type: test` session. Each test is an exercise with `test: <id>`, its steps in `how` and, if needed, `seconds`/`minutes` (a countdown the athlete starts) or `stopwatch: true`. The guide asks them for each result and shows it at the end, so they can tell you in the feedback.
- Before starting, explain the effort scale in words (`coach/method.md`).

## 4. Save and show the progress

1. Add an entry at the end of `results` in `tests.json`. Never delete or change the earlier ones.
2. Run `python3 scripts/coach.py progress` (or work out the table by hand) and show it with one sentence: "from 3 to 5 pull-ups in 6 weeks".
3. Update `level`. It's only a guide, to choose the starting point:
   - **beginner**: can't jog 10 min non-stop, does fewer than 10 knee push-ups, or has never trained consistently;
   - **intermediate**: jogs 20–30 min non-stop, does 10–25 push-ups on the floor, trains regularly;
   - **advanced**: has trained with a plan for more than 2 years and clearly beats the above.
4. Set `next_due` 8 weeks after the test (about 2 months).
5. Tell them in 3 lines how it's going and what changes in the plan.

## `tests.json` format

```json
{
  "battery": ["resting_hr_bpm", "pushups", "plank_s"],
  "reason": "why these tests for this athlete",
  "next_due": "2027-01-10",
  "level": {"endurance": "beginner", "strength": "beginner", "summary": "where they start from, in one line"},
  "results": [
    {"date": "2026-11-15", "values": {"resting_hr_bpm": 68, "pushups": 11, "plank_s": 40}, "notes": "knee push-ups"},
    {"date": "2027-01-10", "values": {"resting_hr_bpm": 65, "pushups": 15, "plank_s": 55}, "notes": ""}
  ]
}
```
