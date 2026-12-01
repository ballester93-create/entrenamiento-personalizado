# Routines

Three scheduled tasks make everything run on its own. The athlete never copies or pastes anything: you read and write the files, and they only answer in the conversation when you ask.

| Task | When | Instruction | What it does |
|---|---|---|---|
| Training · feedback | Every day, about 2 h after the training time | `routine feedback` | If there was a session today with no feedback, ask how it went and wait for the answer in that conversation (`coach/feedback.md`) |
| Training · plan | Every day, 1 h after the feedback one | `routine plan` | If tomorrow is a training day, prepare the session and its guide and let them know (`coach/plan.md`) |
| Training · test | Every week, Monday morning | `routine test` | Only acts every 8 weeks (about 2 months), when `next_due` comes up: prepares the test day (`coach/test.md`) |

The test is a weekly task because not every app allows "every 2 months". Since it only acts when `next_due` comes up, and `next_due` is set 8 weeks after each test, the result is every two months.

The feedback task runs before the plan task so that tomorrow's session already takes today's feedback into account.

## Routine mode

When the instruction is `routine plan`, `routine feedback` or `routine test`, nobody is there when it starts:

- Work in the repository folder. If it has a remote, start with `git pull` and finish with a commit and push to the `main` branch (not to a separate branch: the data has to build up).
- If there's nothing to do (tomorrow isn't a training day, the session already has feedback, no test is due), finish with a single line or no message.
- If the profile is incomplete or the screening blocks it, say so in one line and finish.
- The plan and test routines don't ask questions: they decide with what's there, cautiously, and explain it in `why`.
- The feedback routine does ask: that's its job. When the answer arrives, finish its flow.
- Short, plain messages: the athlete reads them on their phone.

## Creating the routines (`/routines`, or "set up the routines")

1. Suggest times based on `goals.availability.time`: feedback = training time + 2 h (if they train at different times each day, 21:05); plan = 1 h after the feedback one; test = Monday at 08:05. Avoid times exactly on the hour: some apps delay them. Confirm the times and time zone with the athlete in a single question.
2. Create the three tasks with whatever scheduled-task tool you have:
   - name, instruction and frequency (daily, daily, weekly) from the table;
   - working directly in the repository folder (not in a separate copy or *worktree*), so the changes stay;
   - if they run in the cloud, on the GitHub repository, pushing to `main`.
3. If you can't create them yourself, give the athlete the steps for their app (README → "Automatic routines") with the name, time and instruction for each.
4. Ask them to run each task once ("run now") to approve any permissions it asks for, and confirm in 3 lines what has been scheduled.
5. Remind them that if their data goes up to GitHub, the repository must be private.
