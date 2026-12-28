# The dbt project

This turns the football CSV files into three final tables and tests them. It runs on DuckDB, so it needs no server or account.

## Build it

From the top of the repository:

```bash
make install
make dbt
```

## Models

| Model | What it holds |
| --- | --- |
| `stg_games`, `stg_seasons`, `stg_ratings`, `stg_epa`, `stg_recruiting` | One per source file, with clean names and types |
| `mart_era_summary` | One row per coach: the report's main table |
| `mart_season_performance` | One row per season: record, ratings, expected wins and recruiting |
| `mart_unit_swap` | Whether the offense or the defense led each season, by two separate measures |

## Tests

35 tests run on every change. Most check columns, such as required values and valid labels. These seven check the numbers:

| Test | Fails if |
| --- | --- |
| `assert_games_reconcile_to_seasons` | A season's record or points don't match its games |
| `assert_derived_game_columns` | A margin or result doesn't match the score |
| `assert_conference_titles_are_the_sourced_fourteen` | The list of conference title seasons changes |
| `assert_bowl_record_differs_from_postseason` | Conference title games are counted as bowls, a mistake I made once |
| `assert_era_summary_matches_report` | The main table stops matching the published report |
| `assert_games_span_1999_to_2025` | An unfinished season gets into the results |
| `assert_epa_ranks_within_field` | A rank is higher than the number of teams |

`export_web.py` writes the final tables to the file behind the [interactive page](https://johnthesooner.github.io/oklahoma-2026-cws-research/site/explore.html).
