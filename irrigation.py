class IrrigationController:
    """
    Controls the irrigation system for micro-dose water delivery.
    """

    def __init__(self):
        self.total_water_used = 0.0
        self.baseline_water = 0.0  # For calculating water saving

    def create_micro_dose_plan(self, optimal_water):
        """
        Create a micro-dose irrigation plan.
        Returns dose_size, pulses, interval.
        """
        # Simplified plan: divide optimal water into 5 pulses, interval 10 minutes
        pulses = 5
        dose_size = optimal_water / pulses
        interval = 10  # minutes
        return dose_size, pulses, interval

    def calculate_water_saving(self, optimal_water):
        """
        Calculate water saving compared to a baseline (e.g., traditional irrigation).
        Assume baseline is 1.5 times optimal for micro-dose.
        """
        baseline = optimal_water * 1.5
        saving = ((baseline - optimal_water) / baseline) * 100 if baseline > 0 else 0
        return saving

    def deliver_water(self, amount):
        """
        Deliver the specified amount of water using micro-dose plan.
        In a real system, this would interface with pumps/valves.
        """
        dose_size, pulses, interval = self.create_micro_dose_plan(amount)
        saving = self.calculate_water_saving(amount)

        print(f"Delivering micro-dose irrigation...")
        print(f"- Dose Size: {dose_size:.2f} liters")
        print(f"- Pulses: {pulses}")
        print(f"- Interval: {interval} minutes")
        print(f"Water Saving: {saving:.1f}%")

        for pulse in range(pulses):
            print(f"  Pulse {pulse + 1}: Delivering {dose_size:.2f} liters...")
            self.total_water_used += dose_size
            import time
            time.sleep(0.1)  # Simulate pulse time

        print("Water delivery completed successfully.")

    def get_total_water_used(self):
        """
        Get the total water used so far.
        """
        return self.total_water_used
