import numpy as np
from typing import List, Dict

class DataProcessor:
    """A class for processing and analyzing data."""
    
    def __init__(self, data: List[float]):
        self.data = data
        self.processed = False
    
    def calculate_statistics(self) -> Dict[str, float]:
        """Calculate basic statistics for the data."""
        return {
            'mean': np.mean(self.data),
            'median': np.median(self.data),
            'std': np.std(self.data),
            'min': np.min(self.data),
            'max': np.max(self.data)
        }
    
    def normalize_data(self) -> List[float]:
        """Normalize the data to range [0, 1]."""
        min_val = min(self.data)
        max_val = max(self.data)
        if max_val == min_val:
            return [0.0] * len(self.data)
        return [(x - min_val) / (max_val - min_val) for x in self.data]
    
    def filter_outliers(self, threshold: float = 2.0) -> List[float]:
        """Remove outliers using z-score method."""
        mean = np.mean(self.data)
        std = np.std(self.data)
        return [x for x in self.data if abs((x - mean) / std) < threshold]

def main():
    # Sample data
    data = [12.5, 15.3, 18.7, 22.1, 19.8, 100.0, 16.4, 14.9]
    
    # Create processor instance
    processor = DataProcessor(data)
    
    # Calculate statistics
    stats = processor.calculate_statistics()
    print("Statistics:", stats)
    
    # Normalize data
    normalized = processor.normalize_data()
    print("Normalized:", normalized)
    
    # Filter outliers
    filtered = processor.filter_outliers()
    print("Filtered:", filtered)

if __name__ == "__main__":
    main()
