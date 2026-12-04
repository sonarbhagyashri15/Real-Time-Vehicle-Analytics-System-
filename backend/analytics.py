class VehicleAnalytics:

    def __init__(self):
        self.vehicle_counts = {
            "car": 0,
            "motorcycle": 0,
            "bus": 0,
            "truck": 0
        }

        self.total_vehicles = 0
        self.counted_ids = set()
        self.previous_positions = {}

    def count_vehicle(self, vehicle_id, vehicle_type):

        if vehicle_id not in self.counted_ids:

            self.counted_ids.add(vehicle_id)

            if vehicle_type in self.vehicle_counts:
                self.vehicle_counts[vehicle_type] += 1

            self.total_vehicles += 1

        return self.vehicle_counts

    def check_line_crossing(self, vehicle_id, current_y, line_y=300):

        crossed = False

        previous_y = self.previous_positions.get(vehicle_id)

        if previous_y is not None:

            if previous_y < line_y and current_y >= line_y:
                crossed = True

        self.previous_positions[vehicle_id] = current_y

        return crossed

    def get_analytics(self):

        return {
            "total_vehicles": self.total_vehicles,
            "vehicle_counts": self.vehicle_counts
        }


if __name__ == "__main__":

    analytics = VehicleAnalytics()

    analytics.count_vehicle(1, "car")
    analytics.count_vehicle(2, "motorcycle")
    analytics.count_vehicle(3, "bus")

    print(analytics.get_analytics())