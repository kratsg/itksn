from __future__ import annotations

import shlex
import time

import pytest

import itksn


def test_version(script_runner):
    command = "itksn --version"
    start = time.time()
    ret = script_runner.run(shlex.split(command))
    end = time.time()
    elapsed = end - start
    assert ret.success
    assert itksn.__version__ in ret.stdout
    assert not ret.stderr
    # make sure it took less than 1.5s
    assert elapsed < 1.5


def test_parse(script_runner):
    command = "itksn parse 20UPGR92101041"
    ret = script_runner.run(shlex.split(command))
    assert ret.success
    assert "Digital_quad_module" in ret.stdout
    assert not ret.stderr


@pytest.mark.parametrize(
    ("serialnumber", "reason"),
    [
        ("20UPIM1313602014", "trailing"),
        ("20UPIM1313", "incomplete"),
        ("20UPIX13136020", "component_code"),
    ],
)
def test_parse_invalid_serial_number(script_runner, serialnumber, reason):
    ret = script_runner.run(["itksn", "parse", serialnumber])
    assert ret.returncode == 2
    assert not ret.stdout
    assert "Invalid" in ret.stderr
    assert serialnumber in ret.stderr
    assert reason in ret.stderr
    assert "Traceback" not in ret.stderr
