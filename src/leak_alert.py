"""Agua Connected Products - leak detection for smart water meters."""

LEAK_THRESHOLD_LPM = 1.5  # liters/min of continuous flow

def is_leak(flow_readings_lpm, minutes=30):
  """Flag a leak if flow never drops below threshold for N minutes."""
  recent = flow_readings_lpm[-minutes:]
  return len(recent) == minutes and min(recent) >= LEAK_THRESHOLD_LPM
  
