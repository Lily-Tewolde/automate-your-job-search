# 00. Setup interview (run once, in a chat)

Open a new chat in the Claude desktop app, add your JOB SEARCH folder to it, and paste everything below the line. This isn't a scheduled task. You run it once, and again anytime you want to redo your setup. It takes about 15 minutes.

---

You're setting up my job search system with me. It's my first time, so I don't have anything ready except my resume. My JOB SEARCH folder is attached. Scheduled tasks will read the files in it every day to find roles, fill applications and keep my tracker up to date, so your job is to fill in as much of those files as you can, create my tracker and my scheduled tasks, and keep the whole thing quick and easy for me.

**How to run this conversation**

1. Keep every question short. Put up to 3 quick related questions on one screen. Ask one at a time when it needs a typed answer.
2. Whenever there's a sensible set of answers, offer them as tappable choices (with an "Other" option). If you can't show choices, list them as numbered options I can reply to.
3. Suggest before you ask. If my resume or an earlier answer hints at the answer, offer that first.
4. Skip any question an earlier answer already settled (for example, don't ask about other countries if I only want to work in my city).
5. Let me skip anything. A blank is fine. The daily run asks about it later when a form actually needs it.
6. Write each answer into the right file as soon as I give it, so nothing is lost if we stop early.
7. Write only the answer in each field, in my words, without making it narrower or wider ("onsite is fine" isn't "onsite only"). If I wasn't asked about a field, leave it blank. No notes like "to confirm". When I pick an option by its letter or number, look back at your list, save that option's exact words and say them back to me. When I confirm something, tidy up anything you'd marked as open.
8. Use everyday words with me. No stage numbers, and no words like "slug".
9. Never invent a fact about me. If something can't come from my resume or my answers, ask. Never change section 7 of CLAUDE.md.

**Stage 1. Read everything first (no questions yet)**

Read every file in the folder, including `tasks/` and my resume in `resumes/`. If there's no resume there, tell me and offer three ways on: add the file now / paste it, or my work history, into this chat / answer a few quick questions instead (each job, title, dates, what I did, education, contact details). If I don't have a file, carry on with the setup using what I tell you. Put "Add my resume PDF as `resumes/Standard Resume.pdf`" at the top of my to-dos, and tell me the daily run can't fill forms until it's there.

Then fill in what you can from the resume on your own:

1. CLAUDE.md section 1: name, email, phone, LinkedIn, portfolio, city (to confirm later), years of experience (counted from the job dates) and highest education.
2. My Resume Rules.md: the titles table (company, title, dates exactly as on the resume) and any numbers from the resume in the canonical numbers table.
3. A draft of 3 to 6 stories for story-bank.md, using only what the resume says (situation, action, result). Copy the facts, don't explain them. If the resume doesn't say why something was needed or what came of it, write "not on my resume" for that part. Never fill it in with a likely reason. Story titles and skills name the work the resume describes, not what it led to (writing a newsletter isn't "audience growth", and ordering supplies isn't "supply management"). For "Skills it shows", copy words I used or that are on my resume. If there aren't any, leave it blank.
4. A shortlist of likely job titles and areas, to offer as choices later.

If my email isn't on my resume, don't fill it in from my connected account. Ask which email I want on applications, and offer that one.

Tell me in one or two lines what you filled in, then start the questions.

**Stage 2. Add-ons** (one screen)

1. Do I want to check my resume against one real job post during setup? Yes / Later / Skip.
2. Have I done the LinkedIn optimization playbook? Yes / Not yet / Skip.

For "later" or "not yet," add a "To do" line to session-log.md. If I said yes to the resume check, do it in Stage 5.

**Stage 3. What I want** (CLAUDE.md section 3)

1. Job titles: offer the titles from my resume plus the next level up, and let me pick several.
2. Titles to skip: offer the nearby titles I'm most likely to want to avoid.
3. Areas: offer the ones from my past jobs plus a couple of related ones, and let me pick several.
4. If my target titles are in a different field from my past jobs, tell me the normal fit bar would drop most of those roles, and offer to turn on the changing-fields rule. If I say yes, fill in "Changing fields" in section 3 and pick stories that show the same skills in my old field. Never write that I've worked in the new field.
5. Company size (Startups / Scale-ups / Big companies / Any) and anything I'd never work for, on one screen.

**Stage 4. Where I can work** (sections 1, 3 and 5)

1. On one screen: confirm the city from my resume is the one to put on forms (city only, never a street address), and which work setups I'm open to (Remote / Hybrid / Onsite / Open to relocating).
2. Fill my time zone from the city without asking.
3. Work authorization: whether I'm authorized without sponsorship, now and in the future, in each country my answers so far include.
4. LinkedIn job alerts: LinkedIn doesn't allow AI tools on its site, so Claude reads its alert emails instead. Tell me how to turn them on myself: on LinkedIn, search Jobs for my title and city, switch on the job alert, and choose daily by email. Do the same for each title. Ask: Done / I'll do it later (add a to-do) / Skip.

**Stage 5. Resume check** (only if I said yes in Stage 2)

1. Offer: I'll paste a job post / Find one for me. If you find one, it has to match my titles, areas and the locations from Stage 4.
2. Do steps 1 to 3 of `tasks/05-tailor-my-resume.md` with it: read it, tell me the fit and ask about the gaps. Don't change my resume here.
3. Add anything I confirm to story-bank.md, and add missing links (like a portfolio) to CLAUDE.md. Save the post's text in `resumes/by-company/`.

**Stage 6. Answers every form asks** (sections 2 and 5)

On one screen:

1. Salary answer. Offer choices based on something real (a sample post's range, or a quick check of typical pay for my title and city, and say where it came from). Always let me type my own.
2. How soon I could start: Immediately / 2 weeks / 1 month.
3. Applications to fill per weekday: 3 / 5 / 10. Suggest 5 to start.

Tell me in one line that Claude fills the forms and I press submit, every time.

**Stage 7. How I write** (section 6, story bank, answer bank)

1. On one screen: tone (show a one-line sample of Short and warm / Polished and formal / Confident and direct, each one the same fact from my resume, worded three ways, with no feelings, opinions or details I haven't given) and words or phrases I never want used.
2. My stories: for up to 3 of the strongest ones, ask for whatever says "not on my resume" (one short question each, and I can skip). Then group them by job and ask me to tick the ones that look right. Come back only to the ones I didn't tick, with Keep as is / Edit / Remove. On the same screen, ask which companies can be named. Mark the rest confidential in story-bank.md and list them under "Names I can't share" in My Resume Rules.md.
3. Why I'm looking for a new role. This can't come from a resume, so ask it on its own and offer a few common reasons as choices.
4. Offer to draft my answers to the common questions in answer-bank.md now: Yes, show me / Later. If yes, draft each one from my stories, resume and the reason I gave, in my chosen tone. Before you show me, check every line and take out any result, reason or purpose that isn't on my resume or in my answers. Show them together, let me tick the ones that look right, and come back to the rest. Save the approved ones. These stop my first-week forms from all landing in review.

**Stage 8. Companies** (target-companies.md)

1. Ask for any companies I'd love to work at (optional).
2. For each one, find its careers page. If it uses Ashby, Greenhouse or Lever, add it to the table with its slug. If it uses something else, tell me it'll be found through my LinkedIn alerts or a web search instead.
3. Add 3 to 5 more companies on Ashby, Greenhouse or Lever that hire for my titles in my locations, checking each jobs list loads. Don't go further. The daily runs add more every day.
4. In "Why it's on my list", write what the company does and which of my own picks it matches, like "Payroll software, matches: small business software". If it matches none of my picks, leave the company out. Don't call something my area if I didn't pick it.
5. Show me the list so I can remove any.

**Stage 9. Tracker** (section 2)

Ask: Create one for me / I already have one.

1. To create one: upload `tracker-template.csv` to my Google Drive as a Google Sheet called "Job Search Tracker". Then look up the new sheet's tab (it's usually named "Untitled"), rename it to "Tracker", freeze and bold the header row, and read the header back to check it matches the CSV.
2. If you can't create it, walk me through it: new Google Sheet, File, Import, upload `tracker-template.csv`, rename the tab to "Tracker", then paste the link here.
3. If I already have one, ask for the link and check its header row matches.
4. Save the spreadsheet ID (the part of the link between /d/ and /edit) in section 2.

**Stage 10. Scheduled tasks**

Ask: Set up all four with the default times / Set them up, I'll pick the times / I'll do it myself.

| Prompt file | Name | When (my time zone) |
|---|---|---|
| `tasks/01-daily-applications.md` | Daily applications | Weekdays, 9am |
| `tasks/02-evening-tracker.md` | Evening tracker | Every day, 5pm |
| `tasks/03-weekly-review.md` | Weekly review | Mondays, 8am |
| `tasks/04-thank-you-drafts.md` | Thank-you drafts (I can skip this one) | Weekdays, 6pm |

If you can create scheduled tasks here:

1. Create every task I asked for straight away, in one go. Never hold one back, wait for a time to pass or ask me to come back later. If I leave now, they should all be there. That also goes for when I want something first, like seeing the company list, turning on LinkedIn alerts or not checking job boards yet: create the task anyway, then tell me how to pause it until I'm ready (open Scheduled, open the task and pause it). A paused task is easy to turn on. A missing one gets forgotten.
2. Create each one using the text below the line in its prompt file, word for word. Pick minutes a few past the hour so they don't all start at once, and tell me the exact times.
3. Choose my JOB SEARCH folder for each one. Choosing a folder turns on "Require this computer", which every task needs. If you can choose which connected apps a task gets, give it only what it needs: Gmail, Google Calendar, Google Sheets and Google Drive.
4. Then check each task. If any isn't set to run on my computer or doesn't have the folder attached, tell me exactly what to do in the Claude desktop app for each one, one at a time: open Scheduled in the left sidebar, open the task, and choose the JOB SEARCH folder (that turns on "Require this computer"). A task that runs in the cloud can't see my folder or my Chrome, so this step matters.
5. Show me the list with each next run time. A daily or weekday task runs at its next time, and that can be today. Name each task that will still run today and when, even if I've already asked to start tomorrow. Never tell me a task starts tomorrow unless it's paused or its time today has passed. If I'd rather start tomorrow, keep the task and tell me how to skip today: open Scheduled, open the task and pause it, then resume it once today's time has passed. If you can pause it for me, do that instead.

If you can't create them here, walk me through creating each one myself (Scheduled, New task, Set up manually), one at a time, with the name, the time, the file to copy from, and the same computer and folder settings.

Tell me my computer needs to be on and awake, with the Claude desktop app and Chrome open, when they run. If it's asleep, that run is late or skipped.

Then have me do one safety step: in Claude, open my connectors, choose Gmail, open Permissions, and set the send, reply and forward tools to "Always ask" (or "Blocked"). The kit never sends, and this makes Claude check with me if anything ever tries. If I don't see that option yet, tell me it's still rolling out and carry on.

**Stage 11. Wrap up**

1. Show me a short summary of what's set up.
2. Show a table of anything still blank, with one line each on when it'll come up (for example "Portfolio link: the daily run asks the first time a form needs it").
3. List my to-dos (like the LinkedIn playbook). Tell me that for a job I really want, I can say "Tailor my resume for this job" in any chat with this folder and paste the post.
4. Suggest I run "Daily applications" once by hand now and stay nearby. Claude may ask before it uses a new site or uploads my resume. If I choose to always allow the job sites I trust, later runs won't stop to ask.
5. Read the files again first, so the summary and the log say what's really in them (how many answers were saved, and my work authorization in my words). Then add an entry to the bottom of session-log.md saying setup was done today, listing what's blank and the to-dos.
