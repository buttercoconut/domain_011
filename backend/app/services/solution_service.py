class SolutionService:
    def __init__(self):
        pass

    def get_data_points(self, process_id: int):
        # In a real implementation this would query a DB
        from ..app.routes.data_point import DATA_POINTS_DB
        return [dp for dp in DATA_POINTS_DB if dp.process_id == process_id]

    def generate_recommendation(self, data_points):
        # Very naive rule‑based recommendation
        if not data_points:
            return "No data available"
        # Example: if average delivery_time > 10, suggest buffer stock
        delivery_times = [dp.value for dp in data_points if dp.metric == "delivery_time"]
        if delivery_times:
            avg = sum(delivery_times) / len(delivery_times)
            if avg > 10:
                return "Increase buffer stock by 10%"
        return "No specific recommendation"
