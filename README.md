# What changed when Oklahoma football changed coaches

[![CI](https://github.com/johnthesooner/oklahoma-2026-cws-research/actions/workflows/ci.yml/badge.svg)](https://github.com/johnthesooner/oklahoma-2026-cws-research/actions/workflows/ci.yml)

**[Website](https://johnthesooner.github.io/oklahoma-2026-cws-research/site/)** · **[Explore the data](https://johnthesooner.github.io/oklahoma-2026-cws-research/site/explore.html)** · [Case study](docs/CASE_STUDY.md) · [Full report](football/report/OKLAHOMA_FOOTBALL_ERAS_REPORT.md)

I analyzed 356 games from 1999 to 2025, across three head coaches, with Python, dbt and DuckDB.

## What I found

**The coach changed which side of the ball was good, more than how good the team was.** Lincoln Riley's teams paired
elite offenses with weak defenses. Brent Venables reversed that.

| Coach | Seasons | Record | Average offense rank | Average defense rank |
| --- | --- | --- | --- | --- |
| Bob Stoops | 1999–2016 | 190–48 | 15 | 17 |
| Lincoln Riley | 2017–2021 | 56–10 | 2 | 49 |
| Brent Venables | 2022–2025 | 32–20 | 37 | 30 |

*Ranks are national SP+ ranks, which adjust for opponents. They start in 2005. Riley's row includes one bowl that Stoops coached.*

![National rank of Oklahoma's offense and defense by season](football/charts/03_unit_ranks_over_time.png)

- **The SEC schedule was much harder, but I can't say how much it hurt.** It went from 41st hardest on average to 12th.
  Scoring margin fell 4.8 points a game, with a 95% interval from a 15.7-point fall to a 6.0-point rise.
- **Recruiting rank didn't explain good and bad years.** Every class ranked between 3rd and 19th. Within that range,
  class rank explained at most 7% of the variation in win rate.
- **Riley's teams won more close games than expected.** They finished about 6 wins above what their scoring predicted.
  Venables' teams were 3 wins below.

**2026 so far:** 8–4, with a bowl on 2 January 2027. The season joins the analysis once it is complete.

## How it works

1. Python scripts read Wikipedia, ESPN and SP+ pages into CSV files, and check every score against a second source.
2. dbt and DuckDB turn those files into three final tables, with 35 data tests.
3. The tables feed the interactive page. Python makes the report's charts.

| To see | Look at |
| --- | --- |
| SQL models and tests | [`transform/models/`](transform/models), [`transform/tests/`](transform/tests) |
| The score check | [`crosscheck_espn.py`](football/scripts/crosscheck_espn.py) and its [results](football/audit/espn_crosscheck.md) |
| The statistics | [`analyze_football.py`](football/scripts/analyze_football.py) |
| Where sources disagreed, and what I chose | [`docs/contradictions_log.csv`](docs/contradictions_log.csv) |
| My predictions, including the wrong ones | [`docs/predictions_ledger.csv`](docs/predictions_ledger.csv) |

## Run it

```bash
git clone https://github.com/johnthesooner/oklahoma-2026-cws-research.git
cd oklahoma-2026-cws-research
python3 -m venv .venv && source .venv/bin/activate
make install
make dbt
make test
```

`make all` rebuilds every study. `make help` lists the rest.

## What's in each folder

| Folder | Contents |
| --- | --- |
| [`football/`](football) | The main study: data, scripts, tests, charts and report |
| [`transform/`](transform) | The dbt project |
| [`site/`](site) | The website |
| [`baseball/`](baseball) | How a 14–16 SEC team won the 2026 national title |
| [`softball/`](softball) | Four straight titles from 2021 to 2024, and the slide since |
| [`championships/`](championships) | All 47 national titles Oklahoma claims |
| [`docs/`](docs) | Case study, source conflicts, predictions, change history |

I copied the baseball, softball and championships data by hand from cited sources, so treat those as research write-ups.

## Limits

- This is one program with no comparison group. The patterns don't prove that a coach caused them.
- Venables has four complete seasons here, and the SEC era has two.
- ESPN disagreed on six of 356 scores. Other sources showed ESPN's older records were wrong ([details](football/audit/FOOTBALL_DATA_AUDIT.md)).
- Turnovers, penalties and third downs aren't included. They need a data key I don't have.

An AI assistant helped write code, collect figures from public sources and check claims. Code and analysis are under the
[MIT license](LICENSE). The statistics belong to their sources.
