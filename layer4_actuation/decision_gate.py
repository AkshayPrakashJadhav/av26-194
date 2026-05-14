class OperatorReviewGate:
    def __init__(self):
        self.alert_dashboard = []

    def process_decision(self, fusion_decision):
        """Routes recommendations to actuation or human review."""
        if fusion_decision.get('requires_review') or fusion_decision.get('confidence', 0) < 0.9:
            self.escalate_to_human(fusion_decision)
        else:
            self.dispatch_action(fusion_decision)

    def escalate_to_human(self, decision):
        print(f"Escalated to human dashboard: {decision}")
        self.alert_dashboard.append(decision)

    def dispatch_action(self, decision):
        action = decision.get('action')
        if action == 'shift_load':
            print("Actuation: Rescheduling high-draw equipment.")
        elif action == 'hvac_control':
            print("Actuation: Adjusting HVAC set-points.")
        elif action == 'process_tuning':
            print("Actuation: Tuning pressure, speed, or heat.")
