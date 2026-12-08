def find_station(station_list, station_name):
    for i in range(len(station_list)):
        if station_list[i] == station_name:
            return i
    return -1

def count_stops(station_list, start, end):
    starting = find_station(station_list, start)
    ending = find_station(station_list, end)
    if starting == -1 or ending == -1:
        return -1
    return ending - starting 