import time

class FabricTelemetryTracker:
    def __init__(self):
        self.message_counter = 0
        self.total_latency = 0.0

    def profile_message_frame(self, sent_timestamp_ms):
        """Calculates system transmission speed in microseconds"""
        current_time_ms = int(time.time() * 1000)
        # Convert difference into microseconds (1 ms = 1000 microseconds)
        latency_microseconds = (current_time_ms - sent_timestamp_ms) * 1000
        
        if latency_microseconds < 0:
            latency_microseconds = 0  # Guard against clock jitter anomalies
            
        self.message_counter += 1
        self.total_latency += latency_microseconds
        
        avg_latency = self.total_latency / self.message_counter
        
        print(f"📊 [Telemetry Metrics] Msg #{self.message_counter} | "
              f"Current Latency: {latency_microseconds:.2f} μs | "
              f"System Average: {avg_latency:.2f} μs")