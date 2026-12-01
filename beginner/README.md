# Automate your job search: beginner version

This is the job search setup I use every week, cleaned up so you can use it too.

Claude finds roles that actually fit you, fills in the applications in your browser, keeps your tracker up to date from your inbox and drafts your thank-you emails. You check the work and decide what goes out.

No code. Just a folder of files and a few scheduled tasks in Claude.

> **Levels**
> - **Beginner (you're here):** scheduled tasks in Claude on your computer. Copy, paste, fill in your details.
> - **Advanced:** the Claude Code version, for people who want to change how it works under the hood. Coming soon.

## What it does

1. **Finds and fills applications (weekdays, morning).** Claude checks company job boards and LinkedIn, keeps only the roles that match your fit bar, fills each form in Chrome and leaves it open for you to review.
2. **Keeps your tracker up to date (weekdays, evening).** Claude reads your Gmail and calendar and updates your tracker: rejections, interview invites, confirmation emails, next steps.
3. **Reviews your week (Mondays).** Claude looks at what got replies and what didn't, compares the job descriptions, and suggests changes. Nothing changes until you approve it.
4. **Drafts thank-you emails (interview days, optional).** One short thank-you draft per interview, waiting in your Gmail drafts.

Each of these is a scheduled task, so you'll set up 3 scheduled tasks plus 1 optional one. The setup chat creates them for you, or walks you through it if it can't.

## How it works

You copy one folder to your computer, and everything Claude knows about you lives there:

```
JOB SEARCH/
├── CLAUDE.md             your rules: who you are, what you want, how you write
├── answer-bank.md        answers you've already written for application questions
├── story-bank.md         your best work stories, in short form
├── target-companies.md   companies whose job boards Claude checks
├── My Resume Rules.md    your resume facts and what can change (shared with the resume audit)
├── session-log.md        a running log, so each run knows what the last one did
├── tracker-template.csv  the columns for your Google Sheet tracker
├── resumes/              your resume PDF(s)
├── shortlists/           what Claude finds and fills each day
└── tasks/                the prompts (00 is the setup chat, 01 to 04 are the scheduled tasks)
```

Each scheduled task starts fresh and reads these files first. So here's the golden rule:

**You only edit the files. The task prompts stay the same.**

Want Claude to skip agencies, add a job title, change your salary answer? Change it in `CLAUDE.md` and the next run picks it up.

## What Claude does on its own, and what waits for you

| Claude does this on its own | Claude waits for you |
|---|---|
| Searches job boards and filters by your fit bar | Submitting applications (unless you turn auto-submit on) |
| Fills in forms in your Chrome | Anything that needs a password, sign-in or CAPTCHA |
| Updates your tracker sheet | Sending any email or LinkedIn message |
| Writes Gmail **drafts** | Changing your rules after a weekly review |
| Writes notes and logs in your folder | Anything it isn't sure about |

Auto-submit is **off** by default. Once you trust the fills, you can switch it on in `CLAUDE.md` and Claude will submit the forms it's fully confident in.

## What you need

1. A Claude plan with scheduled tasks
2. The Claude desktop app on your computer, with your `JOB SEARCH` folder added
3. Claude in Chrome (the browser extension), with LinkedIn already signed in
4. Gmail, Google Calendar, Google Sheets and Google Drive connected to Claude
5. Your resume as a PDF (plus a Word copy if you'll use the resume audit)

## Start small, it builds as you go

You don't need everything figured out on day one. To start, you need:

1. Your resume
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

1. **Resume audit.** My [resume audit skill](https://github.com/Lily-Tewolde/ai-guides/tree/main/04-resume-audit) checks your resume against a real job post you want, finds gaps, and tailors your resume to it. The setup chat can run the fit check for you on one sample post, which often turns up work you've done but never wrote down. After that, use it on your top roles each week for tailored versions. It shares the `My Resume Rules.md` file with this kit, and it needs a Word (.docx) copy of your resume to tailor.
2. **LinkedIn optimization.** Recruiters will look you up after you apply. My [LinkedIn optimization playbook](https://github.com/Lily-Tewolde/ai-guides/tree/main/02-linkedin-playbook) walks you through your headline, About and experience so your profile matches what you're applying for.

Skip them and everything still runs. You can always add them later.

## Good to know

1. **It won't pad your list.** A day with two strong roles beats a day with ten weak ones. Quiet days are normal.
2. **It never signs in for you.** If a site needs an account (Workday, for example), Claude leaves it for you.
3. **It never sends anything.** Emails are drafts. LinkedIn notes are drafts in a file. You send them.
4. **Keep your filled-in files private.** If you fork this repo, don't push your own `CLAUDE.md`, banks or resume back to a public repo.
5. **You're still the one applying.** Read what Claude filled before you submit. It's your name on it.
