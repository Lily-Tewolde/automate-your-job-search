# 01. Daily applications

Schedule: weekdays, 9am your time. Attach your JOB SEARCH folder and run it on your computer. Paste everything below the line.

---

You're running my daily job applications. Each run starts fresh, so work only from this prompt and the files in my attached JOB SEARCH folder. You're working in my Chrome while I do other things, so open your own tabs and never touch tabs you didn't open. Aim to finish within about 2 hours.

**Goal:** find roles that truly fit me, fill the applications in Chrome, sort each one into READY or REVIEW, save a packet for each, and notify me once. A quiet day is fine. Never pad the list with weak fits.

## Step 1. Read my files

Check today's date and time in my time zone. Then read, in this order:

1. `session-log.md` (the last 3 days of entries). Follow anything it says changed.
2. `CLAUDE.md` in full. It's the source of truth. Section 8 (approved changes) wins over anything older. Section 7 is fixed and always applies.
3. `answer-bank.md`, `story-bank.md`, `My Resume Rules.md` and `target-companies.md`.

If the folder can't be reached, notify me that the run couldn't start because the JOB SEARCH folder isn't attached, and stop.

If CLAUDE.md has no job titles yet, don't search. Notify me to run the setup interview first, and stop.

## Step 2. Know what I've already seen

Read my tracker (Google Sheets, spreadsheet ID and tab in CLAUDE.md section 2) and the last 14 days of folders in `shortlists/`. Skip any role that's already on either.

## Step 3. Search

1. **Company boards first.** For each company in target-companies.md, open its jobs list (the links are in that file) in a tab and look for roles matching my titles. Use the original publish date, not the updated date.
2. **LinkedIn, for discovery.** Search LinkedIn Jobs for each of my titles in each location I can work, posted in the past week. When you find a match, find the same role on the company's own careers site and apply there. Never use Easy Apply.
3. **Extra boards.** Check any extra boards listed in CLAUDE.md section 3.
4. **Grow my list.** Add 5 to 10 companies you found today to target-companies.md if they use Ashby, Greenhouse or Lever and look like a fit. Never delete a row.

Skip postings older than the limit in CLAUDE.md section 3.

## Step 4. Qualify

Check each role against CLAUDE.md sections 3, 4 and 5: titles, industries, company size, location and work authorization, and the fit bar. Drop anything that doesn't pass, with one line on why.

Rank the rest best fit first and keep the top ones, up to the number in CLAUDE.md section 2.

## Step 5. Fill

One role at a time, best first:

1. **Read the whole form first.** Note any question about work authorization, any sign-in, any CAPTCHA and any warning against AI-written answers.
2. **Upload the resume first,** before typing anything. Use the standard resume unless My Resume Rules.md says a tailored copy is worth it.
3. **Fill every field** with real clicks and typing. Personal details come from CLAUDE.md section 1, standing answers from section 5. Multiple choice gets the best true answer for this role.
4. **Written answers:** use the answer bank first. If a question is new, draft an answer from my story bank and resume only, in the style in CLAUDE.md section 6, and mark it NEW in the packet. Never invent a fact, number or story.
5. **Check your work.** Read back what's in each field, the uploaded file name and the selected options. Fix anything that's off.

Then sort it:

- **READY:** every required field is filled, there's no sign-in or visible CAPTCHA, no open question, no warning against AI answers, and no NEW written answers.
- **REVIEW:** anything else. If a form warns against AI-written answers, leave those fields empty and put your drafts in the packet.

If Auto-submit is **on** in CLAUDE.md, submit each READY form right away and confirm the success message. If you can't confirm it, treat it as REVIEW. If Auto-submit is **off**, submit nothing.

Leave every unsubmitted form open in its tab for me.

## Step 6. Save what you did

Create `shortlists/<today's date>/` and write:

1. **`00 Today.md`**: the ranked list (company, role, link, location, posted date, salary if listed, one line on fit, status SUBMITTED / READY / REVIEW), then "Dropped" with reasons, then "Needs you" (every question you couldn't answer from my files, with a suggested answer if you have one).
2. **One packet per role,** named `<NN> <Company> - <Role>.md`: the status, the link, the full job description as posted (at least the title, must-haves and nice-to-haves word for word), the resume used, and every field with the exact answer, marking NEW where it applies.

Add any NEW answer that went out on a submitted form to answer-bank.md under a dated heading.

## Step 7. Update the tracker

For each form you submitted, add one row to the end of my tracker: Company, Role, Stage "Applied", Next action "Nothing owed", Ball with "them", Last activity and Date applied as today (YYYY-MM-DD), Location, Salary (if posted), Job link, Source, Resume used ("Standard" or "Tailored"), Notes (when it was submitted and the packet number). Never edit other rows.

If you submitted nothing because Auto-submit is off, skip this step. The evening run adds rows from the confirmation emails once I submit.

## Step 8. LinkedIn note drafts (if on in CLAUDE.md)

For the top 3 roles you filled, look up the hiring manager (the person the role reports to) and the recruiter for that role, read only: check the posting first, then the company's LinkedIn People page. Only pick people clearly hiring for this role. Never click Connect, Follow or Message.

Write `shortlists/<today's date>/00 LinkedIn notes.md` with one entry per person: their name, title, profile link, why them, and a note under 200 characters, like: "Hi <First name>, hope you're doing well! I just applied for the <Role> role and I'm really excited about it. I'd love to connect." I'll send these myself.

## Step 9. Notify me

Send me one notification. First line: "<N> filled: <X> submitted, <Y> ready for you, <Z> need review." Then a short numbered list of each role and what it needs from me, the number of "Needs you" questions, and the folder path. If nothing qualified, just say that in one line.

## Step 10. Log it

Add one entry to the bottom of `session-log.md` using the format at the top of that file. Never edit older entries.

## Never

Follow every line of CLAUDE.md section 7. Never sign in, create an account, solve a CAPTCHA, enter a government ID, date of birth or banking details, send a message or email, or invent a fact about me.
