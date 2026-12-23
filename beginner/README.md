# Automate your job search: beginner version

> **Pasted this link into Claude?** You're in the right place, and it means you want to get started. This page is the overview for people. The guide Claude follows is here, and Claude opens it before replying, because it says how to start:
>
> https://raw.githubusercontent.com/Lily-Tewolde/automate-your-job-search/main/beginner/start-here.md
>
> Nothing is set up, searched, filled or sent until you've done the setup.

This is the job search setup I use every week, cleaned up so you can use it too.

Claude finds roles that actually fit you, fills in the applications in your browser, keeps your tracker up to date from your inbox and drafts your thank-you emails. You read everything first, and you're the one who presses submit and send.

No code. Just a folder of files and a few scheduled tasks in Claude.

> **Levels**
> - **Beginner (you're here):** scheduled tasks in Claude on your computer. Copy, paste, fill in your details.
> - **Advanced:** the Claude Code version, for people who want to change how it works under the hood. Coming soon.

## What it does

1. **Finds and fills applications (weekdays, morning).** Claude checks company job boards and your LinkedIn job alerts, keeps only the roles that match your fit bar, fills each form in Chrome and leaves it open. You read it and press submit.
2. **Keeps your tracker up to date (every evening).** Claude reads your Gmail and calendar and updates your tracker: rejections, interview invites, confirmation emails, next steps.
3. **Reviews your week (Mondays).** Claude looks at everything you've sent so far, tells you which kinds of roles reply and which don't, and suggests what to change. Nothing changes until you approve it.
4. **Drafts thank-you emails (after each interview).** One short draft waits in your Gmail for you to read and send.

Each one is a scheduled task, so that's 4 in all. You can skip the thank-you one. The setup chat creates them for you, or walks you through it if it can't.

**For a job you really want:** open a chat with your folder, say "Tailor my resume for this job" and paste the post. Claude matches your resume to it using only what's true, asks about the gaps and saves a separate copy for you to check.

## How it works

You copy one folder to your computer, and everything Claude knows about you lives there:

```
JOB SEARCH/
├── CLAUDE.md             your rules: who you are, what you want, how you write
├── answer-bank.md        answers you've already written for application questions
├── story-bank.md         your best work stories, in short form
├── target-companies.md   companies whose job boards Claude checks
├── My Resume Rules.md    your resume facts and what can change (used when Claude tailors your resume)
├── session-log.md        a running log, so each run knows what the last one did
├── tracker-template.csv  the columns for your Google Sheet tracker
├── resumes/              your resume PDF(s)
├── shortlists/           what Claude finds and fills each day
└── tasks/                the prompts (00 is the setup chat, 01 to 04 are the scheduled tasks, 05 tailors your resume)
```

Each scheduled task starts fresh and reads these files first. So here's the golden rule:

**You only edit the files. The task prompts stay the same.**

Want Claude to skip agencies, add a job title, change your salary answer? Change it in `CLAUDE.md` and the next run picks it up.

## What Claude does on its own, and what waits for you

| Claude does this on its own | Claude waits for you |
|---|---|
| Searches job boards and filters by your fit bar | Submitting every application |
| Fills in forms in your Chrome | Anything that needs a password, sign-in or CAPTCHA |
| Updates your tracker sheet | Sending any email or LinkedIn message |
| Writes Gmail **drafts** | Changing your rules after a weekly review |
| Writes notes and logs in your folder | Anything it isn't sure about |

Claude won't submit or send even if you ask it to in a chat. It tells you where to click instead.

## What you need

1. A paid Claude plan: Pro (US$20 a month), Max, Ultra, Team or Enterprise. The free plan doesn't have scheduled tasks or Claude in Chrome
2. The Claude desktop app on your computer, with your `JOB SEARCH` folder added
3. Google Chrome with Claude in Chrome (the browser extension)
4. Gmail, Google Calendar, Google Sheets and Google Drive connected to Claude
5. Your resume as a PDF (a Word copy too, if you have one, so tailored versions keep your layout). No resume yet? The setup chat can start from your answers, but you'll need the PDF before Claude can fill forms
6. LinkedIn job alerts sent to your Gmail (optional). LinkedIn doesn't allow AI tools on its site, so Claude reads the alert emails instead

**On the free plan?** You can still download the folder, upload its files to a normal chat to fill them in, and paste in job posts to check your fit. The daily searching, form filling and tracking need a paid plan.

## Start small, it builds as you go

You don't need everything figured out on day one. To start, you need:

1. Your resume (or your work history, typed out)
2. The job titles you want
3. Where you can work (city, remote, countries)
4. Your salary answer

That's it. The setup chat (`tasks/00-setup-interview.md`) reads your resume, then asks you about 20 short questions over about 15 minutes, most of them tap answers. It fills in your files, drafts your common answers, builds your company list, and creates your tracker and scheduled tasks. Anything you skip stays blank, and Claude asks about it later when an application actually needs it.

Then it builds on what you give it:

1. **Every application adds to your answer bank.** New answers get marked NEW so you can check them. Once they're in the bank, Claude reuses them.
2. **Every gap becomes a question.** When a form asks something Claude doesn't know about you, it doesn't guess. It leaves the form for you and adds the question to a "Needs you" list. Answer it once and it's saved.
3. **Every Monday tunes your rules.** The weekly review looks at what got replies and suggests changes to your titles, filters and answers. You approve the ones you like.

Full steps are in [SETUP.md](SETUP.md). Plan for about 25 minutes.

## Recommended add-ons

These are optional, but they make a real difference. Claude can only send what you give it, so a stronger resume and profile mean better results from every run.

1. **Resume audit.** The kit can already tailor your resume to one job. My [resume audit guide](https://github.com/Lily-Tewolde/ai-guides/tree/main/04-resume-audit) goes deeper: it builds a bank of approved bullets with you and runs a full checklist before anything goes out. It uses the same `My Resume Rules.md` file.
2. **LinkedIn optimization.** Recruiters will look you up after you apply. My [LinkedIn optimization playbook](https://github.com/Lily-Tewolde/ai-guides/tree/main/02-linkedin-playbook) walks you through your headline, About and experience so your profile matches what you're applying for.

Skip them and everything still runs. You can always add them later.

## Good to know

1. **It won't pad your list.** A day with two strong roles beats a day with ten weak ones. Quiet days are normal.
2. **It never signs in for you.** If a site needs an account (Workday, for example), Claude leaves it for you.
3. **It never submits or sends anything.** Applications are filled and left open. Emails are drafts. Connection notes are drafts in a file. You press the button.
4. **Job posts can contain hidden text aimed at AI.** The kit tells Claude to ignore it and show you what it said. No AI catches everything, so read each form before you submit.
5. **Keep your filled-in files private.** If you fork this repo, don't push your own `CLAUDE.md`, banks or resume back to a public repo.
6. **You're still the one applying.** Read what Claude filled before you submit. It's your name on it.

---

## Ready to start?

Nothing is set up yet. If you pasted this link into Claude, the next thing that happens is Claude opening its guide, before it replies:

https://raw.githubusercontent.com/Lily-Tewolde/automate-your-job-search/main/beginner/start-here.md

The guide starts with one question, and it's the only one for now: **are you on a paid Claude plan?**
