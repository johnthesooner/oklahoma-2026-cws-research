# How each figure is graded

Every row in the data files names its source and carries one of these labels.

| Label | Meaning | Example |
| --- | --- | --- |
| `CONFIRMED` | An official source says so, or two independent sources agree | Final scores |
| `REPORTED` | One credible source says so | An opponent's record |
| `ESTIMATED` | I calculated it, and the formula or basis is shown | On-base plus slugging |
| `NOT_FOUND`, `NOT_AVAILABLE` | I couldn't find it, or nobody publishes it | Exit velocity in college baseball |

A label can carry a suffix. `CONFIRMED-score` means only the score is confirmed.

## Rules

1. **Nothing is made up.** A missing figure stays missing.
2. **Estimates show their formula**, so you can redo them.
3. **When sources disagree, both values are recorded** in the [list of source conflicts](contradictions_log.csv), with what I chose and why.
4. **Official sources come first.** The university's own totals replace other sites' figures.
5. **Uncertain results are described that way.** If a range includes zero, the summary gives the range or says only which
   way the result points. I added this rule after publishing a figure whose range included zero.

## To check a number

Find its row in the data file, follow the `source` column, then look it up in that study's source list:
[football](../football/sources/source_log_football.md) or [baseball](../baseball/sources/source_log.md).
The softball and championships files name the source in each row.
