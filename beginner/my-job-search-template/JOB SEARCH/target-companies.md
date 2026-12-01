# Target companies

Companies whose job boards Claude checks directly. Company boards are the most complete and most up to date source, and every posting has its real publish date.

You can start with this list empty. Claude adds 5 to 10 new companies each run from the roles it finds, and you can add your own anytime.

## How Claude reads a board

Most startups use one of three applicant tracking systems. Each has a public list of open jobs:

| System | Board link looks like | Jobs list Claude reads |
|---|---|---|
| Ashby | jobs.ashbyhq.com/**slug** | `https://api.ashbyhq.com/posting-api/job-board/<slug>?includeCompensation=true` |
| Greenhouse | job-boards.greenhouse.io/**slug** | `https://boards-api.greenhouse.io/v1/boards/<slug>/jobs?content=true` |
| Lever | jobs.lever.co/**slug** | `https://api.lever.co/v0/postings/<slug>?mode=json` |

The slug is the company's name in the board link. To add a company, open its careers page, click any job, and copy the slug from the link.

## Companies

| Company | System | Slug | Why it's on my list | Added |
|---|---|---|---|---|
| Example Co | Ashby | example-co | I use their product | 2026-12-01 |
