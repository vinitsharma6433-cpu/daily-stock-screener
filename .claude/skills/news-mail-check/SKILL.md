---
name: news-mail-check
description: "Debugs and changes the daily stock news email. Use when the mail did not arrive, shows old or useless news, or when main.py or the schedule changes."
---

# News mail check
`main.py` reads Google News RSS and mails the first 5 headlines. It does not screen stocks: no price, result or volume data is used. Say so if asked for picks.

## Steps
1. No mail: check the Actions log. A login error means the Gmail app password; the owner renews it in GitHub secrets.
2. Test `fetch_stock_updates()` alone. Do not call `send_email()` in a test.
3. Improvements worth making first: drop headlines older than 24 hours, remove repeats, escape titles before putting them in HTML.
4. The schedule runs every day, weekends too. Cron times are UTC.

## Must stay true
- Output is a list of candidates to study, not buy or sell advice. Keep that wording.
- Never fill a missing number with a guess. Show "not available".
- Give the date and source of every figure.

## Finish
- Work on a new branch, never straight on the default branch. Show the owner the diff in plain words.
- Say honestly what was tested and what was not. Never print or commit secrets.
