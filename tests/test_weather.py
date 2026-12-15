"""Starter tests for the weather module.

These tests deliberately cover only ordinary examples. They show how pytest works,
but they are not a sufficient test suite for the specification in SPECIFICATION.md.
"""
import pytest
from weather import (
    average_temperature,
    filter_by_temperature,
    hottest_measurement,
    parse_measurement,
    parse_time,
)


def test_parse_time_regular_time():
    assert parse_time("14:21") == 861
    assert parse_time("9:5") == 545
    assert parse_time("09:05") == 545
    assert parse_time("9:05") == 545
    with pytest.raises(ValueError):
        parse_time("123:456")
    with pytest.raises(ValueError):
        parse_time("12;22")
    with pytest.raises(ValueError):
        parse_time("24:59")
    with pytest.raises(ValueError):
        parse_time("23:60")
    with pytest.raises(ValueError):
        parse_time("gur:ban")

def test_parse_measurement_regular_line():
    assert parse_measurement("Köln;14:21;21.7") == ("Köln", 861, 21.7)
    assert parse_measurement("    Köln; 14:21    ;21.7   ")
    assert parse_measurement("Wurst;00:00;-1") == ("Wurst", 0, -1.0)
    assert parse_measurement("Banane;23:59;0") == ("Banane", 1439, 0.0)
    with pytest.raises(ValueError):
        parse_measurement("123;Köln;123:321")
    with pytest.raises(ValueError):
        parse_measurement("a;1")
    with pytest.raises(ValueError):
        parse_measurement(23)
    with pytest.raises(ValueError):
        parse_measurement("Köln;24:61;21")
    with pytest.raises(ValueError):
        parse_measurement("Köln:23:56:12.7")
    with pytest.raises(ValueError):
        parse_measurement(";;")
    with pytest.raises(ValueError):
        parse_measurement("Gurke;Gurken;Gurkenanen")
    with pytest.raises(ValueError):
        parse_measurement(";Gurken;Gurkenanen")
    with pytest.raises(ValueError):
        parse_measurement("Gurke;;Gurkenanen")
    with pytest.raises(ValueError):
        parse_measurement("Gurke;Gurken;")
    with pytest.raises(ValueError):
        parse_measurement("")
    with pytest.raises(ValueError):
        parse_measurement("Köln;23:23;21.7;Blabla")
    with pytest.raises(ValueError):
        parse_measurement(None)
        

def test_filter_by_temperature_regular_values():
    measurements = [
        ("Köln", 600, 10.0),
        ("Düsseldorf", 720, 18.5),
        ("Bonn", 900, 25.0),
    ]

    assert filter_by_temperature(measurements, 15.0, 20.0) == [
        ("Düsseldorf", 720, 18.5)
    ]


def test_average_temperature_regular_values():
    measurements = [
        ("Köln", 600, 10.0),
        ("Köln", 720, 20.0),
    ]

    assert average_temperature(measurements, "Köln") == 15.0


def test_hottest_measurement_with_unique_maximum():
    measurements = [
        ("Köln", 600, 10.0),
        ("Düsseldorf", 720, 25.0),
        ("Bonn", 900, 20.0),
    ]

    assert hottest_measurement(measurements) == ("Düsseldorf", 720, 25.0)
