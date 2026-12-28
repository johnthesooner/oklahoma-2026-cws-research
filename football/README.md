# Football, 1999–2025

How Oklahoma football changed across three head coaches, and how much schedule, recruiting and luck had to do with it.

**[Read the report](report/OKLAHOMA_FOOTBALL_ERAS_REPORT.md)** · [Every computed number](data/football_analysis_output.md) · [Charts](charts)

## Folders

| Folder | Contents |
| --- | --- |
| `data/` | Eight CSV files. [What each one holds](data/README.md) |
| `scripts/` | Download, check and analyze the data |
| `tests/` | Tests that run without a network |
| `audit/` | [How every score was checked](audit/FOOTBALL_DATA_AUDIT.md), and the [ESPN comparison](audit/espn_crosscheck.md) |
| `sources/` | [Source list](sources/source_log_football.md) |

## Commands

Run these from the top of the repository.

| Command | What it does |
| --- | --- |
| `make football` | Checks the data, then rebuilds the numbers and charts |
| `make test` | Runs the tests |
| `make football-crosscheck` | Compares every game with ESPN |
| `make football-data-check` | Rebuilds the season and rating tables from their live sources and reports any difference |
| `make football-pbp` | Downloads play-by-play data and rebuilds the expected-points table |
| `make football-2026` | Updates the 2026 season |

The last four need a network. None needs an account or a key.

## A correction

An early version said play-level data wasn't available without a paid key. That was wrong. A free source existed, and it
supported the main finding. Turnovers, penalties, third downs and red-zone figures still need a key, so they are left out.
