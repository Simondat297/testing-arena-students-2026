import pytest
"""Starter tests for the weather module.

These tests deliberately cover only ordinary examples. They show how pytest works,
but they are not a sufficient test suite for the specification in SPECIFICATION.md.
"""

from weather import (
    average_temperature,
    filter_by_temperature,
    hottest_measurement,
    parse_measurement,
    parse_time,
)


def test_parse_time_regular_time():
    assert parse_time("14:21") == 861
    assert parse_time("0:0") == 0
    assert parse_time("00:00") == 0
    assert parse_time("0:59") == 59
    assert parse_time("23:0") == 1380
    assert parse_time("9:05") == 545
    assert parse_time("09:5") == 545
    with pytest.raises(ValueError):
        parse_time("123:456")
    with pytest.raises(ValueError):
        parse_time("11;12")
    with pytest.raises(ValueError):
        parse_time("24:12")
    with pytest.raises(ValueError):
        parse_time("11:60")
    with pytest.raises(ValueError):
        parse_time("Honigkuchen:12")
    with pytest.raises(ValueError):
            parse_time("Honigkuchen:Pferd")


def test_parse_measurement_regular_line():
    assert parse_measurement("Köln;14:21;21.7") == ("Köln", 861, 21.7)
    assert parse_measurement("Oslo;00:00;-12") == ("Oslo", 0, -12.0)
    assert parse_measurement("Oslo;23:59;0") == ("Oslo", 1439, 0.0)
    with pytest.raises(ValueError):
        parse_measurement(None)
    with pytest.raises(ValueError):
        parse_measurement(123)
    with pytest.raises(ValueError):
        parse_measurement("")
    with pytest.raises(ValueError):
        parse_measurement("Berlin;14:21")
    with pytest.raises(ValueError):
        parse_measurement("Berlin;14:21;3.5;extra")
    with pytest.raises(ValueError):
        parse_measurement("Berlin;14:21;3.5;")
    with pytest.raises(ValueError):
        parse_measurement("Berlin,14:21,3.5")
    with pytest.raises(ValueError):
        parse_measurement(";14:21;3.5")
    with pytest.raises(ValueError):
        parse_measurement("   ;14:21;3.5")
    with pytest.raises(ValueError):
        parse_measurement("Berlin;24:00;3.5")
    with pytest.raises(ValueError):
        parse_measurement("Berlin;Honigkuchen;3.5")
    with pytest.raises(ValueError):
        parse_measurement("Berlin;;3.5")
    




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
