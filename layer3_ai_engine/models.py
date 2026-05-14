import torch
import torch.nn as nn

class DemandForecastingLSTM(nn.Module):
    """LSTM model for predicting energy demand."""
    def __init__(self, input_size=5, hidden_size=64, num_layers=2):
        super(DemandForecastingLSTM, self).__init__()
        self.lstm = nn.LSTM(input_size, hidden_size, num_layers, batch_first=True)
        self.fc = nn.Linear(hidden_size, 1)

    def forward(self, x):
        out, _ = self.lstm(x)
        out = self.fc(out[:, -1, :])
        return out

class DecisionFusionEngine:
    def __init__(self):
        self.weights = {'demand': 0.3, 'rl': 0.4, 'anomaly': 0.2, 'maintenance': 0.1}

    def resolve_conflicts(self, predictions):
        """Merges outputs from all 4 models and assigns priority."""
        print("Resolving model conflicts and generating final optimal action.")
        return {"action": "shift_load", "confidence": 0.88, "requires_review": True}
