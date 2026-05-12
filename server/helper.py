import csv
from classes import Stop

def parse_stops_from_csv(file_path: str) -> dict [str, Stop]:
    stops_dict = {}
    with open(file_path, 'r', encoding='utf-8') as f:
        reader = csv.DictReader(f)
        for row in reader:
            new_stop = Stop(
                stop_id=row.get('stop_id', ''),
                stop_code=row.get('stop_code', ''),
                stop_name=row.get('stop_name', ''),
                stop_lat=row.get('stop_lat', 0.0),
                stop_lon=row.get('stop_lon', 0.0),
                location_type=row.get('location_type', 0),
                parent_station=row.get('parent_station', None)
            )
            if new_stop.stop_id:
                stops_dict[new_stop.stop_id] = new_stop
    return stops_dict