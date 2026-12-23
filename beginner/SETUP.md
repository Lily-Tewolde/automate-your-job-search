# Setup

About 25 minutes. Most of it is one chat with Claude. You need a paid Claude plan (Pro or higher), because the free plan doesn't have scheduled tasks or Claude in Chrome.

## Before you start (recommended)

1. **Audit your resume** with my [resume audit guide](https://github.com/Lily-Tewolde/ai-guides/tree/main/04-resume-audit).
2. **Optimize your LinkedIn** with my [LinkedIn optimization playbook](https://github.com/Lily-Tewolde/ai-guides/tree/main/02-linkedin-playbook).

Both are optional. The setup chat can also check your resume against one real job post, and add anything else to your to-do list.

## 1. Copy the folder to your computer

1. [Download the kit](https://github.com/Lily-Tewolde/automate-your-job-search/archive/refs/heads/main.zip) and open the zip file.
2. Open `beginner`, then `my-job-search-template`, and copy the `JOB SEARCH` folder to your Desktop.

Put your resume PDF in `JOB SEARCH/resumes/` and name it `Standard Resume.pdf`. If you have a Word version, add it too, as `Standard Resume.docx`.

No resume yet? Carry on. The setup chat can work from your answers, and you can add the PDF later. Claude can't fill forms until it's there.

## 2. Connect your apps

In Claude, open Settings, then Connectors, and connect:

1. **Gmail** (reads replies and job alerts, and writes drafts)
2. **Google Calendar** (sees interviews)
3. **Google Sheets** and **Google Drive** (your tracker)

Then:

1. **Make Gmail ask before sending.** Claude's Gmail connection is able to send. This kit never does, but to be safe, open Gmail in your connectors, open Permissions, and set the send, reply and forward tools to "Always ask". If you don't see that option yet, skip it.
2. **Install Claude in Chrome** from the Chrome Web Store and sign in with your Claude account. In the desktop app, turn it on in Settings, Connectors. If Claude opens its own browser instead of Chrome, change "Preferred browser" in Settings, Cowork.
3. **Turn on LinkedIn job alerts (optional).** On LinkedIn, search Jobs for your title and city, switch on the job alert and choose daily by email. LinkedIn [doesn't allow AI tools on its site](https://www.linkedin.com/help/linkedin/answer/a1341387), so Claude reads these emails and never opens LinkedIn.

## 3. Run the setup chat

1. Open a new chat in the Claude desktop app and add your `JOB SEARCH` folder to it.
2. Paste the prompt from `JOB SEARCH/tasks/00-setup-interview.md` (everything below the line).
3. Answer Claude's questions. Most are tap answers, and you can skip anything.

In about 15 minutes, the setup chat:

1. Fills in your rules, stories and common answers from your resume and your answers
2. Checks your resume against one real job post, if you want it
3. Starts your target company list
4. Creates your tracker sheet
5. Creates your scheduled tasks

If it can't create the tracker or the scheduled tasks for you, it walks you through doing them yourself, one step at a time.

**Check each task has your folder.** In the desktop app, open Scheduled in the left sidebar, then each task. If the `JOB SEARCH` folder isn't chosen, choose it. That turns on "Require this computer", which the task needs to see your files and your Chrome.

At the end, it shows you what's still blank. That's fine. The daily run asks the first time a form needs it.

## 4. Do a test run

Run "Daily applications" once by hand and stay nearby. Claude may ask before it uses a new site or uploads your resume. If you always allow the job sites you trust, later runs won't stop to ask. A question nobody answers is skipped after about two hours.

Check:

1. The roles it picked actually fit you.
2. The forms it filled are right.
3. The "Needs you" list in today's shortlist file.

To answer the "Needs you" questions, open any chat with your folder added and say: "Read today's Needs you list in my JOB SEARCH shortlists, ask me each question, and save my answers to the right file." Answer once and every future run uses it.

## 5. Your weekly rhythm

1. **Mornings:** review the filled tabs Claude left open and submit the ones you like.
2. **Evenings:** glance at the notification. Your tracker is already updated.
3. **Mondays:** read what's working and reply with the numbers of the changes you approve.
4. **After an interview:** your thank-you draft is waiting in Gmail that evening. Read it and send it.

Your computer needs to be on and awake, with the Claude desktop app and Chrome open, when the tasks run. If it's asleep, that run is late or skipped.

## When there's a job you really want

Open a chat with your `JOB SEARCH` folder added and say:

```text
Tailor my resume for this job: [paste the job post]
```

Claude tells you how well you fit, asks about anything missing, then saves a new copy in `resumes/by-company/` and shows you what changed. Your standard resume stays as it is, and nothing gets made up. Read the new copy, then upload it to the application yourself.

## Doing it by hand instead

If you'd rather not use the setup chat for the tracker or the tasks:

**Tracker:** create a Google Sheet, then File, Import, and upload `JOB SEARCH/tracker-template.csv`. Rename the tab to `Tracker`. Copy the ID from the link (between `/d/` and `/edit`) into `CLAUDE.md` section 2.

**Scheduled tasks:** in the desktop app, open Scheduled, then New task, then Set up manually. Create one per prompt file in `JOB SEARCH/tasks/` (not `00` or `05`). Paste everything below the line and choose your `JOB SEARCH` folder.

| Task | When |
|---|---|
| `01-daily-applications.md` | Weekdays, 9am |
| `02-evening-tracker.md` | Every day, 5pm |
| `03-weekly-review.md` | Mondays, 8am |
| `04-thank-you-drafts.md` (you can skip it) | Weekdays, 6pm |
