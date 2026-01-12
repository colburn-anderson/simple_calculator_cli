from dataclasses import dataclass
from typing import List

class DescriptiveStats:
    @staticmethod

    def mean(values: List[float]) -> float:
        if not values:
            raise ValueError("Cannot compute mean of empty list")
        
        return sum(values) / len(values)