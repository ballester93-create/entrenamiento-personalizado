# entrenamiento-personalizado

Your personal coach, kept in text files. You tell an AI what you want to achieve and how much time you have, and from then on everything runs by itself:

- **every evening** it prepares tomorrow's session: a phone-friendly guide that takes you step by step, explains every exercise and times your rests;
- **every day you train** it asks how it went and adjusts what comes next;
- **every 2 months** it sets up a test so you can see how much you've improved.

You don't need to know anything about training, and you never have to copy or paste anything: the AI reads and writes the files, and you just answer when it asks, typing or by voice.

## How it works

```
/onboard ─► /routines ─► every evening: plan ─► train with the guide ─► the coach asks ─┐
                             ▲                                                            │
                             └───────────────────────────── every day ────────────────────┘
                         every 8 weeks: test
```

| Step | When | What you do |
|---|---|---|
| `/onboard` | Once | Answer a few questions: goal, time, what you do now, health and equipment |
| `/routines` | Once | The AI schedules the three routines |
| Plan routine | Every evening | Nothing: tomorrow's session just arrives |
| Feedback routine | After training | Answer in that conversation how it went |
| Test routine | Every 8 weeks (about 2 months) | Do the tests on the day it tells you |

## What you need

One of these apps. All three work directly on the project folder, which is why there's nothing to copy:

- **Claude Code**: in the terminal, in the **Code** tab of the Claude desktop app, or in the cloud at [claude.ai/code](https://claude.ai/code). It reads `AGENTS.md` from version 2.1.277; with an older one, create a `CLAUDE.md` whose only line is `@AGENTS.md`.
- **Claude Desktop**, in **Cowork** mode.
- **ChatGPT Desktop**, with **Codex**.

To check sessions and build the guide, the AI uses a small Python script: you need Python 3 and `pip install pyyaml`.

## 1. Download it

- With git: `git clone <this-repository-url> entrenamiento-personalizado`
- Without git: on GitHub, **Code → Download ZIP**, and unzip it. No GitHub account needed.

Your copy will hold your health data: if you keep it on GitHub, make the repository **private**.

## 2. Open it with your AI

- **Claude Code**: in the terminal, go into the folder, run `pip install pyyaml` and `claude`. In the desktop app's Code tab, open the folder. In the cloud, start a session with your GitHub repository.
- **Claude Desktop (Cowork)**: open Cowork and choose the project folder as the working folder.
- **ChatGPT Desktop (Codex)**: in Codex, add the folder as a project. Codex reads `AGENTS.md`, where the coach's instructions live.

## 3. Get started · `/onboard`

Type `/onboard` (or "I want to start"). There are 5 short blocks of questions; answer the way you'd talk, typing or by voice:

1. What you want to achieve and by when.
2. Which days and how much time you have.
3. What activity you do now. It's the most important part: the plan starts from there.
4. Health: injuries, things you don't want to do and 6 quick questions. If you answer yes to any of them, the doctor comes first and then the plan.
5. Where you train and with what: home, gym or park; dumbbells, bands, bars or nothing.

## 4. Switch on the routines · `/routines`

They are three scheduled tasks:

| Task | When | Instruction |
|---|---|---|
| Training · feedback | Every day, about 2 h after your training time | `routine feedback` |
| Training · plan | Every day, 1 h after the feedback one | `routine plan` |
| Training · test | Every Monday morning; only acts every 8 weeks | `routine test` |

**The easy way:** type `/routines` (or "set up the routines"). The AI suggests times, asks whether they suit you and creates the three tasks. It works in Claude Code and in Codex, which can create scheduled tasks from the chat; in Cowork, use "Create with Claude" (below).

**By hand**, in each app (button names may vary by version or language):

**Claude Code, on your computer** (Code tab of the desktop app)
1. **Scheduled** → **New task** → **Set up manually**.
2. Name and instruction from the table. Under **Advanced settings**, turn on **Only on this computer** and choose the project folder in **Local folder**.
3. Under **Trigger**: **Daily** (feedback and plan) or **Weekly** (test), at its time. Click **Create**.
4. Click **Run now** once on each task and approve what it asks with "always allow"; that way it won't ask again.
5. It only works with the app open and the computer awake: turn on **Keep computer awake** in the settings.

More information: [desktop scheduled tasks](https://code.claude.com/docs/en/desktop-scheduled-tasks).

**Claude Code, in the cloud** (works with the computer off; needs your repository on GitHub, private)
1. Go to [claude.ai/code/routines](https://claude.ai/code/routines) → **New task** → **Set up manually** (or `/schedule` in the terminal, or in the app: Code → Scheduled → New task → Cloud).
2. Choose your repository, then the name, instruction and frequency (**Daily** or **Weekly**). Times exactly on the hour can run a few minutes late: 21:05 is better than 21:00.
3. Each run opens a new session. To answer the feedback, open today's session.
4. The routines save their changes to `main`. If you see them on `claude/…` branches, check the task's push permissions.

More information: [cloud scheduled tasks](https://code.claude.com/docs/en/routines).

**Claude Desktop (Cowork)**
1. In the sidebar, **Scheduled** → **New task**.
2. **Create with Claude**: ask it to set up the coach's routines; it will ask what it needs and propose all three. Or **Set up manually**: name, instruction, frequency (**Daily** or **Weekly**) and, as the working folder, the project folder.
3. Choosing a folder turns on **Require this computer**: the computer has to be on and the app open.
4. If the folder option doesn't appear, use the Code tab (Claude Code, on your computer).

More information: [scheduled tasks in Cowork](https://support.claude.com/en/articles/13854387-schedule-recurring-tasks-in-cowork).

**ChatGPT Desktop (Codex)**
1. In the sidebar, **Scheduled** → new task. You can also ask for it in a Codex chat inside the project.
2. Choose the project (the folder), the instruction and the frequency (daily or weekly).
3. Choose to work **locally**, not in a *worktree*: otherwise the changes stay in a separate copy and don't build up.
4. The computer has to be on and the app open; on a Mac, turn on **Prevent sleep while running**.
5. In Codex's approval settings, let it edit files and run `python3 scripts/coach.py` without asking every time.

More information: [scheduled tasks in ChatGPT and Codex](https://learn.chatgpt.com/docs/automations).

**In all of them:** turn on the app's notifications so you know when the feedback routine asks you something. Answer in that task's conversation; if your app doesn't let you reply there, open a conversation in the project and say "feedback".

## 5. Train with the guide

Every evening, the plan routine prepares tomorrow's session and checks that it fits your time, uses your equipment and includes nothing you can't do. If your app publishes artifacts (Claude), you get a link to open it on your phone; if not, it's in `sessions/YYYY-MM-DD.html`.

- Tap **Start** and the guide takes you exercise by exercise.
- Each exercise comes with **How to do it** step by step, an easier version in case you can't do it, and a link to videos.
- **See the movement and the muscles**: an animated stick figure shows you the technique (for example, "Arms straight" → "Chin over the bar") and colours the muscles worked. During rests it shows you the next exercise. If your phone has "reduce motion" turned on, you'll see the positions standing still.
- Effort is explained in words: "stop when you feel you could do 2 more".
- Tap **Done** after each set and log how many reps you did with **−** and **+**.
- Rests count down on their own. 10 seconds before the end it tells you **out loud** what's next, for example: "Get ready for the next set: Pull-ups, 3 to 5 reps". Then it beeps 3-2-1 and vibrates. You can add or remove 15 seconds, pause or skip them.
- **Sound off** turns off the beeps and the voice; the heads-up still appears on screen.
- The screen stays on while you train (if your browser allows it).
- If the app you open it in doesn't run the interactive part (for example, ChatGPT's preview on a phone), you'll see a fixed version with everything: exercises, steps, reps, rests and the stick figure in its positions. For the timer and the voice, open it in a browser (Safari or Chrome).
- At the end, the guide shows the reps you did in each set.

## 6. Tell it how it went

A few hours after your training, the feedback routine asks how it went: whether you did all of it, how hard it was, whether anything hurt and your reps (they're at the end of the guide). Answer in that conversation, typing or by voice. With that it saves your feedback and adjusts the next session.

If you want to tell it sooner, type `/feedback`.

## 7. Tests every 2 months

The test routine checks every Monday whether a test is due. When it is (8 weeks after the last one), it prepares the test day: 3–5 simple tests, such as how many push-ups you can do in a row or how long you can hold a plank, with how to do each one. On that day the guide asks for your results and the feedback routine saves them in `tests.json`, one after another.

To see your progress, ask the coach ("show me my progress") or run:

```bash
python3 scripts/coach.py progress
```

```
Test                      2026-10-04  2026-11-15         Change
────────────────────────  ──────────  ──────────  ─────────────
Resting heart rate (bpm)          62          60    -2 (-3 %) ✓
Pull-ups (reps)                    3           5   +2 (+67 %) ✓
Push-ups (reps)                   22          27   +5 (+23 %) ✓
Plank (s)                         70          95  +25 (+36 %) ✓
```

## Effort, from 1 to 10

| Effort | How it feels | Talking | In strength exercises |
|---|---|---|---|
| 1–2 | Very easy | You could sing | — |
| 3–4 | Easy | You chat in full sentences | Plenty of reps left |
| 5–6 | Moderate | You talk in short sentences | You could do 4–5 more |
| 7–8 | Hard | Only a few words come out | You could do 2–3 more |
| 9 | Very hard | You can barely talk | You could do 1 more |
| 10 | All-out | Impossible | Not a single one more |

## Questions

**I don't know the exercises.** You don't need to: each one comes with the steps to do it, a stick figure showing the movement and the muscles worked, the common mistake, an easier version and a link to videos.

**Something hurts.** If it's mild (up to 3 out of 10) and not getting worse, you can carry on. If it's getting worse or it's strong, stop, use the easier version and mention it in the feedback. If it's chest pain, dizziness or shortness of breath, stop and see a doctor.

**I didn't answer the feedback.** No problem: the next session is prepared anyway, cautiously.

**I missed a day.** You don't make it up with two sessions at once: you carry on where you left off.

**My goals, schedule or equipment change.** Type `/onboard` and tell it what has changed. If your training times change, type `/routines` to move them.

**Do I need GitHub?** No. Everything works on a folder on your computer with any of the three apps. GitHub is only needed for routines in the Claude Code cloud (with the computer off). Without it, keep the folder in iCloud Drive, Google Drive or OneDrive so you have a backup.

**Where is my data?** In the files at the root: `goals.yaml`, `athlete.yaml`, `material.yaml`, `tests.json`, `plan.yaml` and the `sessions/` folder. They're plain text: you can open and read them.

## Example

`examples/alex/` is a complete fictional athlete: profile, two tests, the current block, a finished session, tomorrow's session ("Park bars") and a test day. To see their guide:

```bash
python3 scripts/coach.py render 2026-11-29 --root examples/alex
# open examples/alex/sessions/2026-11-29.html in the browser
```

## Structure

```
AGENTS.md            the coach's instructions (read by Claude Code, Codex and other AIs)
goals.yaml           main goal, secondary goals, deadline and time
athlete.yaml         current activity, experience, health and basic data
material.yaml        places and the equipment at each
tests.json           chosen tests, level and history of results
plan.yaml            current block (8 weeks) and typical week
sessions/            one session per day: plan + feedback (.yaml) and guide (.html)
coach/               method and flows: onboarding, test, plan, feedback and routines
templates/           session format, HTML guide and stick figures (figures.json)
scripts/coach.py     checks sessions, builds the guide and shows progress
examples/alex/       example athlete
.claude/skills/      commands /onboard /test /plan /feedback /routines
```

`scripts/coach.py check` checks a session before it's delivered: complete profile and health screening, day and duration, place and equipment, exercises to avoid, that every exercise has its steps, how much to do and its stick figure, unexplained technical words, weight jumps over 10 % and weekly load. If there are errors, `render` doesn't build the guide.

## Disclaimer

These are general training guidelines for adults; they don't replace a doctor or an exercise professional. If you feel pain, dizziness or have any doubt about your health, stop and get advice.

## License

[MIT](LICENSE)
