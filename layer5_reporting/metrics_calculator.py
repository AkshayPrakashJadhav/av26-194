class MetricsCalculator:
    def __init__(self):
        self.history = []

    def evaluate_outcome(self, baseline_kpi, new_kpi):
        """Measure outcomes vs baseline."""
        savings = baseline_kpi['cost'] - new_kpi['cost']
        co2_reduction = baseline_kpi['co2'] - new_kpi['co2']
        efficiency_gain = new_kpi['efficiency'] - baseline_kpi['efficiency']
        
        result = {
            'cost_saved': savings,
            'co2_reduced': co2_reduction,
            'efficiency_gain': efficiency_gain
        }
        self.history.append(result)
        return result

class ContinuousLearningLoop:
    def trigger_retraining(self, new_data, model_performance_drift):
        if model_performance_drift > 0.15:
            print("Drift detected. Triggering continuous learning loop to retrain Layer 3 models.")
            # Feedback to Layer 3
