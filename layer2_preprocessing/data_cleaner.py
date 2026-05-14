import pandas as pd
import numpy as np

class DataCleaner:
    def __init__(self):
        pass

    def remove_outliers(self, df, column, threshold=3):
        """Removes statistical outliers using Z-score."""
        z_scores = np.abs((df[column] - df[column].mean()) / df[column].std())
        return df[z_scores < threshold]

    def fill_gaps(self, df):
        """Fills missing time-series data using interpolation."""
        return df.interpolate(method='time')

class DigitalTwinSync:
    def __init__(self):
        self.state = {}

    def update_state(self, sensor_data):
        """Sync incoming physical data to virtual state."""
        self.state.update(sensor_data)
        return self.state

    def simulate_change(self, control_action):
        """Safe simulation before applying to Layer 4."""
        # TODO: implement physics-based or data-driven simulation
        pass
