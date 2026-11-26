import pytest

from resilient_agent.cli import SCENARIOS, main


@pytest.mark.parametrize("scenario", sorted(SCENARIOS))
def test_every_scenario_runs(scenario, capsys):
    status = main(["demo", scenario])
    out = capsys.readouterr().out
    assert "spent" in out
    assert status == (1 if scenario == "budget" else 0)


def test_outage_opens_the_breaker(capsys):
    main(["demo", "outage"])
    assert "reason=circuit open" in capsys.readouterr().out


def test_json_trace(capsys):
    main(["demo", "normal", "--json"])
    assert '"event": "cache_hit"' in capsys.readouterr().out


def test_list(capsys):
    assert main(["demo", "--list"]) == 0
    assert "outage" in capsys.readouterr().out
