import pytest

from weather import (
    average_temperature,
    filter_by_temperature,
    hottest_measurement,
    parse_measurement,
    parse_time,
)

# PARSE_TIME()
VALID_PARSE_TIME = [
    ("12:38", 758),
    ("04:02", 242),
    ("10:9", 609),
    ("00:00", 0),
    ("23:59", 1439),
]

INVALID_PARSE_TIME = [
    ("11:11:11"),
    ("dreizehn : neunundvierzig"),
    ("43.9:10.1"),
    ("24:59"),
    ("-12:60"),
]


@pytest.mark.parametrize("time, expected", VALID_PARSE_TIME)
def test_parse_time_valid(time, expected):
    assert parse_time(time) == expected


@pytest.mark.parametrize("time", INVALID_PARSE_TIME)
def test_parse_time_invalid(time):
    with pytest.raises(ValueError):
        parse_time(time)


# PARSE_MEASUREMENTS()
VALID_PARSE_MEASUREMENTS = [
    ("düsseldorf; 11:11; 5.7", ("düsseldorf", 671, 5.7)),
    ("    nyc; 22:22 ; 18.2", ("nyc", 1342, 18.2)),
]

INVALID_PARSE_MEASUREMENTS = [
    ("tokyo; 20.2"),
    (42, 42, 42),
    ("     ; 12:00; 2.0"),
    ("la; 14; 17"),
    ("seoul; 13:00     ; siebzehn"),
    ("rome; 17 : 12; True"),
    ("a; 12:0; 11; no"),
]


@pytest.mark.parametrize("text, expected", VALID_PARSE_MEASUREMENTS)
def test_parse_measurements_valid(text, expected):
    assert parse_measurement(text) == expected


@pytest.mark.parametrize("text", INVALID_PARSE_MEASUREMENTS)
def test_parse_measurements_invalid(text):
    with pytest.raises(ValueError):
        parse_measurement(text)


# FILTER_BY_TEMPERATURE()
VALID_FILTER_BY_TEMP = [
    (
        [("a", "12:00", 2), ("b", "13:00", 4), ("c", "14:00", 9)],
        2,
        5,
        [("a", "12:00", 2), ("b", "13:00", 4)],
    ),
    ([("a", "12:00", 5)], 2, 5, [("a", "12:00", 5)]),
]

INVALID_FILTER_BY_TEMP = [([("a", "12:00", 5)], 10, 2)]


@pytest.mark.parametrize("measurements, lower, upper, expected", VALID_FILTER_BY_TEMP)
def test_filter_by_temp_valid(measurements, lower, upper, expected):
    assert filter_by_temperature(measurements, lower, upper) == expected


@pytest.mark.parametrize("measurements, lower, upper", INVALID_FILTER_BY_TEMP)
def test_filter_by_temp_invalid(measurements, lower, upper):
    with pytest.raises(ValueError):
        filter_by_temperature(measurements, lower, upper)


# AVERAGE_TEMPERATURE()

VALID_AVERAGE_TEMPERATURE = [
    ([("köln", "12:00", 10), ("köln", "13:00", 20)], "köln", 15),
    ([("berlin", "12:00", 0), ("köln", "13:00", 10)], "köln", 10),
    ([("köln", "12:00", 10), ("köln", "13:00", 11)], "köln", 10.5),
]

INVALID_AVERAGE_TEMPERATURE = [
    ([], "köln"),
    ([("berlin", "12:00", 10)], "köln"),
    ([("Köln", "12:00", 10)], "köln"),
]


@pytest.mark.parametrize("measurements, city, expected", VALID_AVERAGE_TEMPERATURE)
def test_average_temp_valid(measurements, city, expected):
    assert average_temperature(measurements, city) == expected


@pytest.mark.parametrize("measurements, city", INVALID_AVERAGE_TEMPERATURE)
def test_average_temp_invalid(measurements, city):
    with pytest.raises(ValueError):
        average_temperature(measurements, city)


# HOTTEST_MEASUREMENTS()

VALID_HOTTEST_MEASUREMENTS = [
    ([("köln", "12:00", 10), ("berlin", "13:00", 20)], ("berlin", "13:00", 20)),
    ([("köln", "14:00", 20), ("berlin", "12:00", 20)], ("berlin", "12:00", 20)),
    ([("köln", "12:00", 20), ("berlin", "12:00", 20)], ("köln", "12:00", 20)),
]

INVALID_HOTTEST_MEASUREMENTS = [([])]


@pytest.mark.parametrize("measurements, expected", VALID_HOTTEST_MEASUREMENTS)
def test_hottest_measurement_valid(measurements, expected):
    assert hottest_measurement(measurements) == expected


@pytest.mark.parametrize("measurements", INVALID_HOTTEST_MEASUREMENTS)
def test_hottest_measurement_invalid(measurements):
    with pytest.raises(ValueError):
        hottest_measurement(measurements)
