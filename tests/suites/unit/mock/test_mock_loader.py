import asyncio
import json
from logging import getLogger
from pathlib import Path

import pytest

from libs.context.base import RequestContext, reset_request_context, set_request_context
from libs.mock.loader import MockLoader


def _write_mock(root: Path, protocol: str, file: str, payload: dict) -> None:
    target = root / protocol / file
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(json.dumps(payload), encoding="utf-8")


@pytest.fixture
def loader(tmp_path: Path) -> MockLoader:
    _write_mock(tmp_path, "http", "get_user/default.json", {"user": {"id": "default"}})
    _write_mock(tmp_path, "http", "get_user/scenario_a.json", {"user": {"id": "scenario"}})
    return MockLoader(root=tmp_path, logger=getLogger("MOCK_LOADER_UNIT"))


@pytest.fixture
def scenario_a():
    token = set_request_context(RequestContext(test_scenario="scenario_a"))
    yield "scenario_a"
    reset_request_context(token)


@pytest.mark.unit
def test_resolve_scenario_file_uses_existing_scenario(loader: MockLoader, scenario_a: str) -> None:
    resolved = loader.resolve_scenario_file("http", "get_user/default.json")

    assert resolved == "get_user/scenario_a.json"


@pytest.mark.unit
def test_resolve_scenario_file_falls_back_to_default(loader: MockLoader) -> None:
    token = set_request_context(RequestContext(test_scenario="unknown"))
    try:
        resolved = loader.resolve_scenario_file("http", "get_user/default.json")
    finally:
        reset_request_context(token)

    assert resolved == "get_user/default.json"


@pytest.mark.unit
def test_resolve_scenario_file_ignores_non_default_files(
        loader: MockLoader,
        scenario_a: str,
) -> None:
    resolved = loader.resolve_scenario_file("http", "get_user/scenario_a.json")

    assert resolved == "get_user/scenario_a.json"


@pytest.mark.unit
def test_get_raw_data_reads_scenario_file(loader: MockLoader, scenario_a: str) -> None:
    raw = asyncio.run(loader.get_raw_data("http", "get_user/default.json"))

    assert json.loads(raw) == {"user": {"id": "scenario"}}


@pytest.mark.unit
def test_get_raw_data_reads_default_without_scenario(loader: MockLoader) -> None:
    raw = asyncio.run(loader.get_raw_data("http", "get_user/default.json"))

    assert json.loads(raw) == {"user": {"id": "default"}}
