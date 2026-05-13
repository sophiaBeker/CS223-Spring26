import os
import json
import calendar

def read_data(filename):
    if not os.path.exists(filename):
        return {}

    with open(filename, "r") as file:
        data = json.load(file)

    if isinstance(data, str) and data.isdigit():
        return int(data)

    return data

def write_data(data, filename):
    #write data to file
    with open(filename, "w") as file:
        json.dump(data, file)

def max_temperature(data):
    #return datetime with highest temp
    return max(data, key=lambda key: data[key]["t"])

def min_temperature(data):
    #return datetime with lowest temp
    return min(data, key=lambda key: data[key]["t"])

def max_humidity(data):
    #return datetime with highest humidity
    return max(data, key=lambda key: data[key]["h"])

def min_humidity(data):
    #return datetime with lowest humidity
    return min(data, key=lambda key: data[key]["h"])

def search_by_date(data, date):
    #return readings dictionary for exact datetime
    return data.get(date, {})

def tot_rain(data, date):
    #return total rainfall for matching entries
    total = 0.0
    for key, readings in data.items():
        if date in key:
            total += readings["r"]
    return total

def heading():
    #return the report heading
    return f'{"Date":25} {"Time":13} {"Temperature":18} {"Humidity"} {"Rain":>15}'

def _format_date_time(key):
    #convert YYYYMMDDhhmmss into formatted strings
    year = int(key[0:4])
    month = int(key[4:6])
    day = int(key[6:8])
    hour = int(key[8:10])
    minute = int(key[10:12])
    second = int(key[12:14])

    date_str = f"{day} {calendar.month_name[month]} {year}"
    time_str = f"{hour:02d}:{minute:02d}:{second:02d}"
    return date_str, time_str

def report(data, key):
    #return formatted weather report
    if key not in data:
        return heading()

    date_str, time_str = _format_date_time(key)
    readings = data[key]

    line = f'{date_str:25} {time_str:13} {readings["t"]:18} {readings["h"]:<8} {readings["r"]:>15.1f}'
    return heading() + "\n" + line

def report_historical(data):
    #return report for highest/lowest temp and humidity
    keys = [
        max_temperature(data),
        min_temperature(data),
        max_humidity(data),
        min_humidity(data),
    ]

    lines = [heading()]
    for key in keys:
        date_str, time_str = _format_date_time(key)
        readings = data[key]
        line = f'{date_str:25} {time_str:13} {readings["t"]:18} {readings["h"]:<8} {readings["r"]:>15.1f}'
        lines.append(line)

    return "\n".join(lines)