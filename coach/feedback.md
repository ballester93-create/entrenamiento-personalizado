# Feedback

After training, one minute. The daily `routine feedback` routine asks for it (`coach/routines.md`), or the athlete does with `/feedback`. The athlete answers in the conversation, typing or by voice: they don't copy anything.

## 1. Is there anything to ask?

Look for today's session (or the most recent one) without feedback. In routine mode, if there was no session today or it already has feedback, finish without a message.

## 2. Ask

One short message, with the session title. At the end, the guide shows their reps and results so they can tell you:

1. Did you do the whole session, part of it, or couldn't you? (If part or none, what happened?)
2. How hard was it, from 1 to 10? (1 = like a stroll, 10 = the most you could do)
3. Did anything hurt? Where, from 0 to 10, and did it get worse while you trained?
4. How many reps did you get in each set (they're at the end of the guide)? On test days: what results did you get?
5. Anything else? How you slept, how you felt… (a voice note is fine).

If they answer by voice, take the data from the transcript; if something is unclear, ask one thing only.

## 3. Save

- Fill in `feedback:` in `sessions/YYYY-MM-DD.yaml` in the format of `templates/session.yaml`. By default, in the most recent session without feedback.
- If it's a test day, add the results at the end of `results` in `tests.json` (`{"date": …, "values": {…}, "notes": …}`) without touching the earlier ones, and follow step 4 of `coach/test.md` (progress, level and `next_due` 8 weeks later).
- If tomorrow's session is already planned and this feedback changes something, adjust it and build the guide again.
- If there's a remote: `git pull` before writing and, when done, commit and push to `main`.

## 4. Act

- Pain ≥ 4 out of 10, or the same pain in 2 sessions → add it to `athlete.yaml → health.injuries` and avoid what causes it.
- Pain ≥ 6 out of 10, sharp, with swelling or tingling → recommend they get it checked and don't load that area.
- Chest pain, dizziness, fainting, palpitations or unusual shortness of breath → they stop and see a doctor. Set the matching screening item to `true` with `cleared: false`: that blocks the plan.
- If they give you data from their watch or bike (heart rate, pace, power), add it to `notes`.

## 5. Reply

2–3 plain lines: acknowledge what they did, give one useful fact ("5 pull-ups in the first round: one more than Thursday") and say what changes next time. If tomorrow is a training day, tell them the session will be ready tonight (or that you've already adjusted it).
