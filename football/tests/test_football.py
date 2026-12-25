"""Offline unit tests for the football module's pure helpers and for the
committed datasets' internal consistency. Runs with no network access.

    python3 -m pytest football/tests -q
"""
from __future__ import annotations

import sys
from pathlib import Path

import pandas as pd
import pytest

ROOT = Path(__file__).resolve().parents[1]          # football/
sys.path.insert(0, str(ROOT / "scripts"))

import football_lib as fl  # noqa: E402

FIX = Path(__file__).parent / "fixtures"


# ---------------------------------------------------------------- pure functions
@pytest.mark.parametrize("season,era", [
    (1999, "Stoops"), (2016, "Stoops"), (2017, "Riley"), (2021, "Riley"),
    (2022, "Venables"), (2025, "Venables"), (2026, "Venables"),
])
def test_era_boundaries(season, era):
    assert fl.era_for_season(season) == era


def test_era_before_1999_raises():
    with pytest.raises(ValueError):
        fl.era_for_season(1998)


def test_pythagorean_symmetric_and_bounded():
    assert fl.pythagorean_wins(300, 300, 12) == pytest.approx(6.0)
    assert 0 <= fl.pythagorean_wins(500, 100, 13) <= 13
    assert fl.pythagorean_wins(500, 100, 13) > fl.pythagorean_wins(300, 300, 13)
    assert fl.pythagorean_wins(0, 0, 12) == 0.0


def test_pythagorean_known_value():
    # 2000 OU: 481 PF, 194 PA over 13 games (fixture-independent sanity value)
    exp = fl.pythagorean_wins(481, 194, 13)
    assert 11.5 < exp < 13.0


@pytest.mark.parametrize("margin,expected", [(8, True), (-8, True), (3, True), (9, False), (-20, False), (0, True)])
def test_one_score(margin, expected):
    assert fl.is_one_score(margin) is expected


def test_conference_switch():
    assert fl.conference_for_season(2023) == "Big 12"
    assert fl.conference_for_season(2024) == "SEC"


def test_aggregate_seasons_from_fixture():
    g = pd.read_csv(FIX / "games_sample.csv")
    agg = fl.aggregate_seasons(g).set_index("season")
    # fixture: 2020 has 3 rows (2 W, 1 L); 2024 has 2 rows (1 W, 1 L)
    assert agg.loc[2020, "W"] == 2 and agg.loc[2020, "L"] == 1
    assert agg.loc[2020, "PF"] == 48 + 35 + 53
    assert agg.loc[2020, "PA"] == 0 + 38 + 45
    assert agg.loc[2024, "G"] == 2
    assert agg.loc[2024, "margin_pg"] == pytest.approx(((20 + 24) - (21 + 3)) / 2)


def test_aggregate_ignores_pending_rows():
    g = pd.DataFrame({
        "season": [2026, 2026], "result": ["W", ""], "ou_pts": [51, ""],
        "opp_pts": [0, ""], "status": ["FINAL", "PENDING"],
    })
    agg = fl.aggregate_seasons(g)
    assert agg.loc[0, "G"] == 1 and agg.loc[0, "W"] == 1


def test_dedupe_games():
    g = pd.read_csv(FIX / "games_sample.csv")
    doubled = pd.concat([g, g.iloc[[0]]])
    assert len(fl.dedupe_games(doubled)) == len(g)


def test_lag_join_alignment():
    seasons = pd.DataFrame({"season": [2014, 2015, 2016]})
    rec = pd.DataFrame({"class_year": [2012, 2013], "rank_247_composite": [11, 16]})
    out = fl.lag_join(seasons, rec, lag=3).set_index("season")
    assert out.loc[2015, "rank_247_composite_lag3"] == 11
    assert out.loc[2016, "rank_247_composite_lag3"] == 16
    assert pd.isna(out.loc[2014, "rank_247_composite_lag3"])


# ---------------------------------------------------------- committed datasets
DATA = ROOT / "data"
HAS_DATA = (DATA / "games_football.csv").exists() and (DATA / "seasons_football.csv").exists()


@pytest.mark.skipif(not HAS_DATA, reason="datasets not built yet")
def test_games_crossfoot_to_seasons():
    games = pd.read_csv(DATA / "games_football.csv")
    seasons = pd.read_csv(DATA / "seasons_football.csv").set_index("season")
    agg = fl.aggregate_seasons(games).set_index("season")
    for s, row in agg.iterrows():
        assert row["W"] == seasons.loc[s, "W"], f"{s} wins mismatch"
        assert row["L"] == seasons.loc[s, "L"], f"{s} losses mismatch"
        assert row["PF"] == seasons.loc[s, "PF"], f"{s} PF mismatch"
        assert row["PA"] == seasons.loc[s, "PA"], f"{s} PA mismatch"


@pytest.mark.skipif(not HAS_DATA, reason="datasets not built yet")
def test_games_no_2026_and_result_matches_score():
    games = pd.read_csv(DATA / "games_football.csv")
    assert games["season"].max() == 2025
    assert games["season"].min() == 1999
    won = games["ou_pts"] > games["opp_pts"]
    assert (won == (games["result"] == "W")).all()
    assert games.duplicated(subset=["season", "date", "opponent"]).sum() == 0


@pytest.mark.skipif(not HAS_DATA, reason="datasets not built yet")
def test_2020_covid_season_short():
    games = pd.read_csv(DATA / "games_football.csv")
    assert len(games[games.season == 2020]) == 11


@pytest.mark.skipif(not HAS_DATA, reason="datasets not built yet")
def test_anchor_records():
    seasons = pd.read_csv(DATA / "seasons_football.csv").set_index("season")
    assert (seasons.loc[2000, "W"], seasons.loc[2000, "L"]) == (13, 0)
    assert (seasons.loc[2024, "W"], seasons.loc[2024, "L"]) == (6, 7)
    assert (seasons.loc[2025, "W"], seasons.loc[2025, "L"]) == (10, 3)
    stoops = seasons[seasons.era == "Stoops"]
    assert (stoops.W.sum(), stoops.L.sum()) == (190, 48)
    riley = seasons[seasons.era == "Riley"]
    # Riley-era seasons sum to 56-10 because the 2021 Alamo Bowl (W) was coached
    # by interim Bob Stoops; Riley's personal record is 55-10.
    assert (riley.W.sum(), riley.L.sum()) == (56, 10)


# ---------------------------------------- regression tests for audited defects
@pytest.mark.skipif(not HAS_DATA, reason="datasets not built yet")
def test_conference_titles_are_the_fourteen_sourced_seasons():
    """The conf_title column was originally set by an ad-hoc heuristic. These 14 seasons are
    independently sourced (Big 12 champions list + OU program page); 2003 must NOT appear —
    OU won the division that year but lost the Big 12 title game 7-35."""
    seasons = pd.read_csv(DATA / "seasons_football.csv")
    got = sorted(seasons[seasons.conf_title == "Y"].season)
    assert got == [2000, 2002, 2004, 2006, 2007, 2008, 2010, 2012, 2015, 2016, 2017, 2018, 2019, 2020]
    assert 2003 not in got


@pytest.mark.skipif(not HAS_DATA, reason="datasets not built yet")
def test_derived_game_columns_match_scores():
    games = pd.read_csv(DATA / "games_football.csv")
    assert (games.margin == games.ou_pts - games.opp_pts).all()
    assert ((games.margin.abs() <= fl.ONE_SCORE_MARGIN) == (games.one_score == "Y")).all()


@pytest.mark.skipif(not HAS_DATA, reason="datasets not built yet")
def test_derived_season_columns_match_inputs():
    s = pd.read_csv(DATA / "seasons_football.csv")
    assert (s.G == s.W + s.L).all()
    assert ((s.win_pct - s.W / s.G).abs() < 0.001).all()
    assert ((s.margin_pg - (s.PF - s.PA) / s.G).abs() < 0.01).all()


@pytest.mark.skipif(not HAS_DATA, reason="datasets not built yet")
def test_corrected_opponent_ranks_are_applied():
    """Two opponent ranks are corrected against OU's own article; regressions here would
    silently reintroduce a sourced error."""
    games = pd.read_csv(DATA / "games_football.csv")
    hou = games[(games.season == 2016) & (games.opponent == "Houston")].iloc[0]
    ttu = games[(games.season == 2005) & (games.opponent == "Texas Tech")].iloc[0]
    assert hou.opp_rank == 15, "2016 Houston was AP #15, not #14"
    assert ttu.opp_rank == 21, "2005 Texas Tech was AP #21, not #19"


@pytest.mark.skipif(not HAS_DATA, reason="datasets not built yet")
def test_postseason_and_bowl_records_are_distinct():
    """'Postseason' includes conference title games; the bowl/CFP-only record is different.
    Conflating them printed Stoops 16-10 and Riley 6-3 where the bowl records are 9-9 and 2-3."""
    games = pd.read_csv(DATA / "games_football.csv")
    bowls = games[games.game_type.isin(["BOWL", "BCS_TITLE", "CFP_SEMI", "CFP_R1"])]
    post = games[games.game_type != "REG"]
    def rec(d, era):
        e = d[d.era == era]
        return int((e.result == "W").sum()), int((e.result == "L").sum())
    assert rec(bowls, "Stoops") == (9, 9) and rec(post, "Stoops") == (16, 10)
    assert rec(bowls, "Riley") == (2, 3) and rec(post, "Riley") == (6, 3)
    assert rec(bowls, "Venables") == (0, 4)


@pytest.mark.skipif(not HAS_DATA, reason="datasets not built yet")
def test_ratings_ranks_in_range_and_seasons_unique():
    r = pd.read_csv(DATA / "ratings_football.csv")
    assert r.season.is_unique
    for c in [c for c in r.columns if c.endswith("_rank")]:
        v = pd.to_numeric(r[c], errors="coerce").dropna()
        assert v.between(1, 136).all(), f"{c} out of range"
    assert int(r[r.season == 2021].sp_def_rank.iloc[0]) == 57, "2021 SP+ defense rank is #57"


@pytest.mark.skipif(not HAS_DATA, reason="datasets not built yet")
def test_unfinished_games_carry_no_score():
    """A game that has kicked off but not finished is not a result. The tracker distinguishes
    FINAL / IN_PROGRESS / PENDING, and only FINAL may carry a score — a partial score published
    as a result is the live-reporting failure this project's rules exist to prevent."""
    t = pd.read_csv(DATA / "season_2026_tracker.csv", dtype=str, keep_default_na=False)
    assert set(t.status) <= {"FINAL", "IN_PROGRESS", "PENDING"}
    unfinished = t[t.status != "FINAL"]
    assert (unfinished.ou_pts.str.strip() == "").all()
    assert (unfinished.opp_pts.str.strip() == "").all()
    assert (unfinished.result.str.strip() == "").all()
    final = t[t.status == "FINAL"]
    assert (final.ou_pts.str.strip() != "").all()
    for r in final.itertuples():
        assert (int(r.ou_pts) > int(r.opp_pts)) == (r.result == "W")


# ---------------------------------------------------------------- 2026 tracker parsing
import update_2026 as u26  # noqa: E402


@pytest.mark.parametrize("text,expected", [
    ("September 12", "2026-09-12"),
    ("January 2, 2027", "2027-01-02"),      # bowl games carry their own year
    ("January 2", "2027-01-02"),            # and belong to the next year when they don't
    ("TBD", None),
])
def test_wiki_dates(text, expected):
    assert u26.parse_wiki_date(text) == expected


@pytest.mark.parametrize("dash", ["-", "–", "—", "―", "−", "‑"])
def test_wiki_scores_accept_every_dash_editors_use(dash):
    assert u26.parse_wiki_score(f"21{dash}13") == (21, 13)


def test_wiki_unplayed_game_has_no_score():
    assert u26.parse_wiki_score("") is None


def test_tied_sp_plus_teams_share_a_rank(monkeypatch):
    """The source prints ties in an arbitrary order, so its printed rank can't be trusted."""
    import build_ratings as br
    rows = "1. Texas 20.0 (40.0/20.0) 2. {} 9.5 (27.9/17.8) 3. {} 9.5 (25.9/17.8) 4. Rice 1.0 (20.0/19.0)"
    for order in (("Auburn", "Oklahoma"), ("Oklahoma", "Auburn")):
        monkeypatch.setattr(br, "get", lambda *a, page=rows.format(*order), **k: page)
        assert br.sp_modern(2024, refresh=False)["sp_rank"] == 2
