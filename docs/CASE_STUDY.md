# Case study: what changed when Oklahoma changed coaches

**Question.** Oklahoma football had three head coaches from 1999 to 2025. How much of the change in results came from the
coach, and how much from schedule, recruiting and luck?

**Why it's hard.** One program has few seasons, public sources disagree, and the obvious averages mislead.

## What I did

1. **Built the game log from public pages.** A script reads 27 Wikipedia season articles and produces 356 games.
2. **Checked every score against ESPN.** 350 matched. I looked up the other six in third sources, and ESPN's older records
   were wrong each time.
3. **Modeled it in dbt and DuckDB.** 35 data tests cover things like season records matching the game log and the results
   table matching the published report.
4. **Tested whether each finding holds up.** I used bootstrap intervals for the small samples, and changed the formula and
   cutoffs for the close-game results.

## What I found

- The coach changed which unit was good. Riley's offenses averaged 2nd nationally and his defenses 49th. Venables'
  averaged 37th and 30th, and his 2025 defense ranked 4th.
- The SEC schedule was much harder, but two seasons can't show how much that lowered the results.
- Recruiting rank explained at most 7% of the variation in win rate.

## What I got wrong and fixed

- **I marked play-level data as unavailable because it needed a paid key.** A free source existed. I added it, and it
  supported the main finding.
- **I reported a point estimate the data couldn't support.** An early version said the schedule explained about 40% of the
  decline. The interval included zero, so I removed the number.
- **I mixed up two records.** Conference title games were counted as bowls. A dbt test now fails if that happens again.
- **The season tracker broke on a dash.** It couldn't read scores typed with an unusual dash, and dated the January bowl
  to the wrong year. Both cases now have tests.

## What I'd do next

- Add 2026 after the 2 January bowl, and settle my logged prediction for the season.
- Extend the play-level data back to 2004 so it covers all three coaches.
- Compare against programs that didn't change coaches or conferences.
