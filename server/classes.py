class Stop:
    def __init__(self, stop_id, stop_code, stop_name, stop_lat, stop_lon, zone_id=None, stop_url=None, location_type=0, parent_station=None):
        self.stop_id = str(stop_id)
        self.stop_code = str(stop_code)
        self.stop_name = stop_name
        self.lat = self._safe_float(stop_lat)
        self.lon = self._safe_float(stop_lon)
        self.zone_id = zone_id
        self.location_type = self._safe_int(location_type)
        self.parent_station = parent_station if parent_station else None

    def _safe_float(self, value):
        try:
            return float(value)
        except (TypeError, ValueError):
            return 0.0  # Or handle as a "null" coordinate

    def _safe_int(self, value, default=0):
        try:
            return int(value)
        except (TypeError, ValueError):
            return default
        
    def __repr__(self):
        return f"<Stop {self.stop_id}: {self.stop_name}>"