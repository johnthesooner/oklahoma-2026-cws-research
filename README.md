# Oklahoma football, 1999–2025: what changed when the coach changed

[![CI](https://github.com/johnthesooner/oklahoma-2026-cws-research/actions/workflows/ci.yml/badge.svg)](https://github.com/johnthesooner/oklahoma-2026-cws-research/actions/workflows/ci.yml)
**[Explore the data](https://johnthesooner.github.io/oklahoma-2026-cws-research/site/explore.html)** · [Football report](football/report/OKLAHOMA_FOOTBALL_ERAS_REPORT.md) · [dbt project](transform/) · [Case study](PORTFOLIO_CASE_STUDY.md)

An analysis of 356 games across three head coaches, built with Python, dbt and DuckDB. Every final score was checked
against a second source. The repo also holds three smaller studies, including how a 14–16 SEC baseball team won the
2026 national title.

## What I found

**1. The coach changed which side of the ball was good, more than how good the team was.** Lincoln Riley's teams paired
elite offenses with weak defenses. Brent Venables reversed that.

| Coach | Seasons | Record | Average offense rank | Average defense rank |
| --- | --- | --- | --- | --- |
| Bob Stoops | 1999–2016 | 190–48 | 15 | 17 |
| Lincoln Riley | 2017–2021 | 56–10 | 2 | 49 |
| Brent Venables | 2022–2025 | 32–20 | 37 | 30 |

*Ranks are national SP+ ranks, which adjust for opponents. They start in 2005. The Riley row includes one bowl coached by Stoops.*

![National rank of Oklahoma's offense and defense by season](football/charts/03_unit_ranks_over_time.png)

**2. The SEC schedule was much harder, but I can't say how much it hurt.** Oklahoma's schedule went from 41st
hardest on average (2021–23) to 12th (2024–25). Its scoring margin fell by 4.8 points a game, but the 95% interval
runs from a 15.7-point fall to a 6.0-point rise. Two seasons are too few.

**3. Recruiting rank didn't explain good and bad years.** Every class from 2002 to 2026 ranked between 3rd and 19th.
Within that range, class rank explained at most 7% of the variation in win rate two or three years later.

**4. Riley's teams won more close games than their scoring predicted.** They finished about 6 wins above
expectation over five seasons and went 20–7 in games decided by 8 points or fewer. Venables' teams were 3 wins below, at
9–10. This kind of luck didn't carry over from one year to the next.

**2026 so far:** Oklahoma went 8–4 and plays its bowl on 2 January 2027. The pattern held, with a defense ranked 4th and an
offense ranked 111th of 139 in expected points per play. The season joins the analysis once it is complete.

## How it works

```
Wikipedia season pages ─┐
ESPN schedules ─────────┼─> Python ingest ─> CSVs ─> dbt + DuckDB ─> 3 tables ─> interactive page
ESPN and SP+ ratings ───┘   (stops if sources     (35 data tests)
                             disagree on a score)  └─> report and charts
```

| To review | Look at |
| --- | --- |
| dbt models and tests | [`transform/models/`](transform/models), [`transform/tests/`](transform/tests) |
| Checking scores against a second source | [`football/scripts/update_2026.py`](football/scripts/update_2026.py), [cross-check results](football/audit/espn_crosscheck.md) |
| Statistics: intervals and sensitivity checks | [`football/scripts/analyze_football.py`](football/scripts/analyze_football.py) |
| Where sources disagreed, and what I chose | [`data/contradictions_log.csv`](data/contradictions_log.csv) |
| Predictions, including the ones I missed | [`data/predictions_ledger.csv`](data/predictions_ledger.csv) |

## Run it

```bash
git clone https://github.com/johnthesooner/oklahoma-2026-cws-research.git
cd oklahoma-2026-cws-research
python3 -m venv .venv && source .venv/bin/activate
make install
make dbt          # build the DuckDB tables and run 35 data tests
make test         # Python tests, no network needed
make football     # checks, analysis and charts
```

`make all` rebuilds every module. `make football-data-check` rebuilds the football tables from their live sources and
reports any difference.

## The other studies

These use data I transcribed by hand from cited sources. They have format and consistency checks but no automated
ingest, so treat them as research write-ups.

| Study | Main finding |
| --- | --- |
| [Baseball, 2026](report/OKLAHOMA_2026_CWS_RESEARCH_REPORT.md) | Oklahoma was 19–17 against tournament teams all season, then went 11–2 in the NCAA Tournament and won the title |
| [Softball](softball/report/OKLAHOMA_SOFTBALL_DYNASTY_REPORT.md) | Four straight titles from 2021 to 2024. The decline since came from pitching: team ERA rose from 0.96 in 2023 to 3.09 in 2026 |
| [All national titles](championships/report/OKLAHOMA_NATIONAL_CHAMPIONSHIPS.md) | 47 claimed titles. 40 are NCAA team titles and 7 are football poll titles |

## Limits

- **One program, no comparison group.** These are patterns, not proof that a coach caused them.
- **Few seasons.** Venables has four complete ones and the SEC era has two.
- **ESPN disagreed on six of 356 scores.** Other sources showed ESPN's older records were wrong. The
  [football audit](football/audit/FOOTBALL_DATA_AUDIT.md) covers each one.
- **Turnovers, penalties and third downs aren't included.** They need a data key I don't have.
- **Sources can change.** A weekly job compares the football tables with their live sources and opens an issue if they differ.

## How AI was used

An AI assistant helped write code, collect figures from public sources and check claims. The football tables rebuild from
committed scripts. In every dataset, each row names its source and how well confirmed it is.

Code and analysis are under the [MIT license](LICENSE). The statistics belong to their sources.
