def testparse_time(time_text):
    assert parse_time("14:21") == 861
    assert parse_time("00:00") == 0
    assert parse_time("23:59") == 1439

def testparse_measurment(line):
    assert parse_measurment("Köln; 14:21 ; 21.7; hffh") == ValueError
    assert parse_measurment(Köln; 14:21 ; 21.7) == ValueError
    assert parse_measurment(Köln; 14:21 ; 21) == ValueError
    assert parse_measurment(; 14:21 ; 21.7) == ValueError

def testfilter_by_temperature(measurements, lower, upper):
    assert filter_by_temperature(measurements, 20.0, 15.0) == ValueError

def average_temperature(measurements, city):
    average_temperature([], "Köln") == ValueError

