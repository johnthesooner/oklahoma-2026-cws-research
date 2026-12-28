# Baseball, 2026

Oklahoma went 14–16 in the SEC and entered the NCAA Tournament unranked. Then it won the national title. This study asks
how much of that was a good team with a misleading record, and how much was a hot three weeks.

**[Read the report](report/OKLAHOMA_2026_CWS_RESEARCH_REPORT.md)** · [Charts](charts)

- Against teams that made the tournament, Oklahoma was 19–17 all season.
- In the tournament it went 11–2 and outscored opponents 118–53.
- My model made Oklahoma a slight underdog in the final game. It won 13–2, and the wrong call stays in the
  [prediction list](../docs/predictions_ledger.csv).

## Folders

| Folder | Contents |
| --- | --- |
| `data/` | 26 CSV files, copied by hand from cited sources. [What each one holds](data/README.md) |
| `scripts/` | Data checks and analysis |
| `charts/` | 25 charts and the script that draws the first ten |
| `report/` | The report, a [longer working analysis](report/APPENDIX_FULL_ANALYSIS.md), and a [2027 outlook](report/OKLAHOMA_BASEBALL_FUTURE_OUTLOOK.md) written before the final game |
| `sources/` | [Source list](sources/source_log.md) |

`make build` checks the data and redraws the charts.
