PYTHON ?= python3
# dbt runs through the same interpreter as everything else. A path such as .venv/bin/python is
# made absolute so it still works after `cd transform`. A bare name such as python3 is left for PATH.
DBT ?= $(if $(findstring /,$(PYTHON)),$(abspath $(PYTHON)),$(PYTHON)) -m dbt.cli.main

.DEFAULT_GOAL := help
.PHONY: help install validate charts build softball championships dbt dbt-docs football football-2026 football-pbp football-data football-data-check football-crosscheck test social site all clean

help: ## Show this help
	@echo "make install              Install the Python packages"
	@echo "make all                  Rebuild all four studies"
	@echo "make football             Check the football data, then rebuild its numbers and charts"
	@echo "make build                Same for baseball"
	@echo "make softball             Same for softball"
	@echo "make championships        Same for the national titles"
	@echo "make dbt                  Build the dbt tables and run 35 data tests"
	@echo "make test                 Run the Python tests (no network)"
	@echo "make validate             Check every data file"
	@echo "make site                 Refresh the website's charts and data"
	@echo "make social               Redraw the social media charts"
	@echo ""
	@echo "These need a network:"
	@echo "make football-crosscheck  Compare every game with ESPN"
	@echo "make football-data        Rebuild the season and rating tables from their sources"
	@echo "make football-data-check  Report any difference from those sources"
	@echo "make football-pbp         Download play-by-play data"
	@echo "make football-2026        Update the 2026 season"

install: ## Install dependencies
	$(PYTHON) -m pip install -r requirements.txt

validate: ## Validate datasets
	$(PYTHON) baseball/scripts/validate_data.py
	$(PYTHON) softball/scripts/validate_softball.py
	$(PYTHON) championships/scripts/validate_championships.py
	$(PYTHON) football/scripts/validate_football.py

charts: ## Regenerate charts
	$(PYTHON) baseball/charts/make_charts.py

build: ## Full reproducible build (validate -> charts -> manifest)
	$(PYTHON) baseball/scripts/build_report_assets.py

softball: ## Validate + rebuild the softball module
	$(PYTHON) softball/scripts/validate_softball.py
	$(PYTHON) softball/scripts/analyze_softball.py

championships: ## Validate + rebuild the all-sports championships module
	$(PYTHON) championships/scripts/validate_championships.py
	$(PYTHON) championships/scripts/analyze_championships.py

football-2026: ## Refresh the in-progress 2026 tracker from ESPN + Wikipedia (cross-checked)
	$(PYTHON) football/scripts/update_2026.py

football-pbp: ## Download key-free play-by-play and rebuild football/data/epa_football.csv (network; ~55MB/season cached)
	$(PYTHON) football/scripts/ingest_pbp.py

football-data: ## Regenerate the football seasons + ratings tables from source (network; cached)
	$(PYTHON) football/scripts/build_seasons.py
	$(PYTHON) football/scripts/build_ratings.py

football-data-check: ## Verify the committed football tables still match a fresh rebuild
	$(PYTHON) football/scripts/build_seasons.py --check
	$(PYTHON) football/scripts/build_ratings.py --check

football: ## Validate + rebuild the football eras module (1999-2025)
	$(PYTHON) football/scripts/validate_football.py
	$(PYTHON) football/scripts/analyze_football.py

football-crosscheck: ## Second-source check of the football game log against ESPN's schedule API (network; cached)
	$(PYTHON) football/scripts/crosscheck_espn.py

dbt: ## Build the dbt + DuckDB warehouse and run its data tests
	cd transform && DBT_PROFILES_DIR=. $(DBT) deps --quiet && DBT_PROFILES_DIR=. $(DBT) build

dbt-docs: ## Generate and serve the dbt lineage docs
	cd transform && DBT_PROFILES_DIR=. $(DBT) docs generate && DBT_PROFILES_DIR=. $(DBT) docs serve

test: ## Offline unit + dataset-consistency tests
	$(PYTHON) -m pytest football/tests -q

social: ## Generate social-media assets (carousel + GIF) from the championships data
	$(PYTHON) championships/social/scripts/make_social_assets.py

site: ## Build the landing page's assets and the explorer data bundle
	$(PYTHON) site/build_site.py
	$(PYTHON) transform/export_web.py

all: build softball championships football ## Rebuild everything (baseball + softball + championships + football)

clean: ## Remove generated manifest and caches
	rm -f baseball/build_manifest.json
	find . -name "__pycache__" -type d -prune -exec rm -rf {} +
	find . -name "*.pyc" -delete
