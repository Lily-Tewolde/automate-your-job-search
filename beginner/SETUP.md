# Setup

About 25 minutes. Most of it is one chat with Claude.

## Before you start (recommended)

1. **Audit your resume** with my [resume audit skill](https://github.com/Lily-Tewolde/ai-guides/tree/main/04-resume-audit).
2. **Optimize your LinkedIn** with my [LinkedIn optimization playbook](https://github.com/Lily-Tewolde/ai-guides/tree/main/02-linkedin-playbook).

Both are optional. The setup chat asks about them too. It can run the audit's fit check for you against one sample post, and add anything else to your to-do list.

## 1. Copy the folder to your computer

Download this repo and copy the `JOB SEARCH` folder (inside `my-job-search-template/`) to your Desktop.

Put your resume PDF in `JOB SEARCH/resumes/` and name it `Standard Resume.pdf`. If you'll use the resume audit, add the Word version too, as `Standard Resume.docx`.

## 2. Connect your apps

In Claude, connect:

1. **Gmail** (reads replies and writes drafts)
2. **Google Calendar** (sees interviews)
3. **Google Sheets** and **Google Drive** (your tracker)

Then install **Claude in Chrome** and make sure you're signed in to LinkedIn in that Chrome.

## 3. Run the setup chat

1. Open a new chat in the Claude desktop app and add your `JOB SEARCH` folder to it.
2. Paste the prompt from `JOB SEARCH/tasks/00-setup-interview.md` (everything below the line).
3. Answer Claude's questions. Most are tap answers, and you can skip anything.

In about 15 minutes, the setup chat:

1. Fills in your rules, stories and common answers from your resume and your answers
2. Runs the resume audit's fit check, if you want it
3. Starts your target company list
4. Creates your tracker sheet
5. Creates your scheduled tasks

If it can't create the tracker or the scheduled tasks for you, it walks you through doing them yourself, one step at a time.

**One step you'll likely do yourself:** each scheduled task has to run on your computer with your `JOB SEARCH` folder attached, or it can't see your files or your Chrome. If the setup chat can't set that for you, it tells you exactly where to turn it on in the desktop app for each task.

At the end, it shows you what's still blank. That's fine. The daily run asks the first time a form needs it.

## 4. Do a test run

Run "Daily applications" once by hand and watch what it does. Check:

1. The roles it picked actually fit you.
2. The forms it filled are right.
3. The "Needs you" list in today's shortlist file.

To answer the "Needs you" questions, open any chat with your folder added and say: "Read today's Needs you list in my JOB SEARCH shortlists, ask me each question, and save my answers to the right file." Answer once and every future run uses it.

## 5. Your weekly rhythm

1. **Mornings:** review the filled tabs Claude left open and submit the ones you like.
2. **Evenings:** glance at the notification. Your tracker is already updated.
3. **Mondays:** read the weekly review and reply with the numbers of the changes you approve.
4. **Interview days:** your thank-you draft is waiting in Gmail. Read it and send it after the call.

Your computer needs to be on and awake, with the Claude desktop app open, when the tasks run.

## Turning on auto-submit (later)

Once you trust the fills, open `CLAUDE.md` and change `Auto-submit: off` to `Auto-submit: on`. Claude will then submit the forms it's fully confident in and leave the rest for you. I'd wait at least a week before turning it on.

## Doing it by hand instead

If you'd rather not use the setup chat for the tracker or the tasks:

**Tracker:** create a Google Sheet, then File, Import, and upload `JOB SEARCH/tracker-template.csv`. Rename the tab to `Tracker`. Copy the ID from the link (between `/d/` and `/edit`) into `CLAUDE.md` section 2.

**Scheduled tasks:** create one per prompt file in `JOB SEARCH/tasks/` (not `00`). Paste everything below the line, attach your `JOB SEARCH` folder and set it to run on your computer.

| Task | When |
|---|---|
| `01-daily-applications.md` | Weekdays, 9am |
| `02-evening-tracker.md` | Weekdays, 5pm |
| `03-weekly-review.md` | Mondays, 8am |
| `04-thank-you-drafts.md` (optional) | Weekdays, 7am |
