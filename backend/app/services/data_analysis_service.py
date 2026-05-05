import statistics
from typing import List
from ..models.data_point import DataPoint

class DataAnalysisService:
    def __init__(self, window_size: int = 5, threshold: float = 2.0):
        self.window_size = window_size
        self.threshold = threshold

    def moving_average(self, values: List[float]) -> List[float]:
        ma = []
        for i in range(len(values)):
            window = values[max(0, i - self.window_size + 1):i + 1]
            ma.append(sum(window) / len(window))
        return ma

    def detect_anomalies(self, values: List[float]) -> List[int]:
        ma = self.moving_average(values)
        anomalies = []
        for i, (v, m) in enumerate(zip(values, ma)):
            if abs(v - m) > self.threshold:
                anomalies.append(i)
        return anomalies

    def analyze(self, data_points: List[DataPoint]):
        # Group by metric
        metrics = {}
        for dp in data_points:
            metrics.setdefault(dp.metric, []).append(dp)
        result = {}
        for metric, dps in metrics.items():
            values = [dp.value for dp in sorted(dps, key=lambda x: x.timestamp)]
            ma = self.moving_average(values)
            anomalies = self.detect_anomalies(values)
            result[metric] = {
                "moving_average": ma,
                "anomalies": [dps[i].timestamp for i in anomalies],
            }
        return result
