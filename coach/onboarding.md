# Onboarding

Fills in `goals.yaml`, `athlete.yaml` and `material.yaml` in a conversation of about 10 minutes. It's also used to update the profile.

## How to ask

- At the start, explain that there are 5 short blocks of questions and that they can answer by typing or by voice, in their own words.
- One block at a time. Turn their answers into the fields; never make them fill in YAML.
- Questions without technical terms. If they say "I don't know", suggest a sensible option and ask if it fits.
- Don't ask for data you won't use.

## 1. Goal and deadline → `goals.yaml`

- "What would you like to achieve?" in their own words: lose 5 kg, run 5 km, get stronger, move without back pain…
- If they name several: "If you could only achieve one, which would it be?". That one goes in `main`; the rest in `secondary`.
- Make it measurable (`target`) and give it a date (`deadline`). If the deadline isn't realistic, say so with simple numbers and suggest another.
- Ask why it matters to them (`why`): it motivates and helps decide.

## 2. Available time → `goals.yaml`

Which days of the week, how many minutes each day and at what time. Variations ("I have more time on Sundays") go in `notes`.

## 3. What they do now → `athlete.yaml` (the most important part)

- "What physical activity have you done in the last month?" For each one: what it is, how many times a week and how many minutes.
- "How hard is it, from 1 to 10? 1 is like sitting down, 5 is it takes effort but you can talk in short sentences, 10 is the most you can do". It goes in `effort`.
- If they do nothing, `current_activity: []`. No judgement: it's the starting point.
- Experience: `never`, `stopped` (what they used to do and how long ago) or `regular` (what, and since when).

## 4. Health and limitations → `athlete.yaml`

- Injuries or pain: where, since when and what makes it worse → `health.injuries`.
- Exercises or activities they can't or don't want to do → `health.avoid`, with short names ("burpee", "jumping", "running uphill").
- Screening. Ask these questions as written, yes or no:
  1. Has a doctor ever told you that you have a heart condition? → `heart_condition`
  2. Do you feel pain or tightness in your chest, at rest or during effort? → `chest_pain`
  3. Do you have high blood pressure, or have you been told to keep an eye on it? → `high_blood_pressure`
  4. Do you get dizzy to the point of losing your balance, or have you fainted in the last year? → `dizziness_or_fainting`
  5. Are you pregnant or have you given birth in the last 6 months? (if it doesn't apply, it's a no) → `pregnancy`
  6. Do you take medication regularly for an illness? → `medication`
- **Any yes** → `medical_clearance.cleared: false`. Say it naturally: "Before we plan anything, see your doctor and tell them what you want to do. When they give you the go-ahead, let me know, along with anything they tell you to avoid." Finish onboarding, but no tests or plans until `cleared: true`, with the date and restrictions (which go into `avoid` or `restrictions`).

## 5. Basic data → `athlete.yaml`

Age and height. Weight only if the goal needs it (losing or gaining weight), and ask first. Sex is optional: it's only used to compare with reference tables.

## 6. Where and with what → `material.yaml`

- Places: home, gym, park, street…
- The actual equipment at each place, with useful detail: dumbbell weights, band colours, whether the bike measures power, whether the park has bars… "Nothing" is fine too: they train with their own bodyweight.
- A fully equipped gym is written `gym: full`.

## 7. Wrapping up

1. Write the three files, keeping their comments.
2. Run `python3 scripts/coach.py check` if you can, and fix anything missing.
3. Summarise what you understood in 4–5 lines and ask them to confirm.
4. Next step: `/test` (or the doctor, if the screening calls for it).
