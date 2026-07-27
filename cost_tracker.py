import time

class CostTracker:

    def __init__(self):
        self.total_tokens = 0
        self.total_cost = 0.0
        self.start_time = time.time()

    def add_usage(self, input_tokens, output_tokens):
        """
        Approximate tracking.
        Replace with real API usage if available.
        """

        total = input_tokens + output_tokens

        self.total_tokens += total

        # Example pricing (adjust for your model later)
        self.total_cost += total * 0.0000005

    def elapsed(self):
        return round(time.time() - self.start_time, 2)

