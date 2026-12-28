# Baseball data

Each file is copied by hand from public sources. Every row names its source and says how well confirmed it is:
`CONFIRMED`, `REPORTED`, `ESTIMATED`, `NOT_FOUND` or `NOT_AVAILABLE` ([what these mean](../../docs/grading.md)).

`make validate` checks columns, row counts, labels and sources.

## Season and tournament

| File | One row is |
| --- | --- |
| `game_log.csv` | A game, 64 in all, through the first game of the finals (42–22). The final record was 43–23 |
| `postseason_games.csv` | A postseason game, 14 in all, including the finals |
| `game_log_enriched.csv` | A postseason game with runs by inning, attendance and home runs |
| `team_batting.csv`, `team_pitching_fielding.csv` | A team statistic, Oklahoma against its opponents |
| `hitters.csv`, `pitchers.csv` | A player's season |
| `pitching_usage.csv` | One pitcher in one postseason game |
| `player_postseason_splits.csv`, `lineups_postseason.csv` | A hitter's game, and a batting order |
| `record_and_rankings.csv`, `ratings.csv`, `betting.csv` | A record or ranking, a rating system, and a betting line |

## Comparisons with other teams

| File | One row is |
| --- | --- |
| `cws_field.csv` | A College World Series team, 2021 to 2025, plus Oklahoma in 2026 |
| `champions.csv` | A national champion since 2000 |
| `opponents_2026.csv`, `cws_opponents.csv` | A team Oklahoma played |
| `historical_cws_context.csv`, `game3_preview.csv` | A fact used in the write-up |

## Looking ahead to 2027

These were written in June 2026 and hold estimates: `roster_future_outlook.csv`, `mlb_draft_risk.csv`,
`transfer_portal_watch.csv`, `recruiting_pipeline.csv`, `returning_production.csv`, `sec_competitive_landscape.csv` and
`future_scenarios.csv`.

## Good to know

- Season statistics stop after the first game of the finals, because that was the last official total.
- On-base plus slugging (`OPS`) is calculated here, even in rows marked `CONFIRMED`.
- In `postseason_games.csv`, `opp_seed` mixes regional and national seeds.
- Files ending in `_output.md` are written by the scripts. Don't edit them by hand.
- College baseball doesn't publish some advanced statistics, such as exit velocity, so they aren't here.
