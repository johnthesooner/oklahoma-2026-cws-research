# The website

Three plain HTML pages with no framework: `index.html` (the findings), `explore.html` (every game and season) and
`titles.html` (every national title). GitHub Pages serves them at
[johnthesooner.github.io/oklahoma-2026-cws-research/site](https://johnthesooner.github.io/oklahoma-2026-cws-research/site/).

To preview, run this from the top of the repository and open http://localhost:8000:

```bash
python3 -m http.server --directory site 8000
```

After the data changes, run `make all`, `make dbt` and `make site` to refresh the charts and `data/explorer.json`.
