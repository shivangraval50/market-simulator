#!/usr/bin/env python3
"""
Test latency tracking
"""

import sys
import os
sys.path.insert(0, os.path.dirname(os.path.dirname(__file__)))

from latency_tracker.latency_monitor import LatencyTracker
import numpy as np

def test_latency_recording():
    """Test recording latencies"""
    tracker = LatencyTracker(window_size=10, alpha=0.2)
    
    # Record some latencies
    for i in range(20):
        tracker.record_latency("TEST_VENUE", 100 + i)
    
    # Should have data
    assert tracker.total_measurements == 20
    assert "TEST_VENUE" in tracker.venue_ema
    
    # EMA should be close to recent values
    current = tracker.get_current_latency("TEST_VENUE")
    assert 100 < current < 120

def test_best_venues():
    """Test best venue selection"""
    tracker = LatencyTracker()
    
    # Record latencies for multiple venues
    tracker.record_latency("FAST", 100)
    tracker.record_latency("MEDIUM", 150)
    tracker.record_latency("SLOW", 200)
    
    best = tracker.get_best_venues(top_n=2)
    
    assert len(best) == 2
    assert "FAST" in best

def main():
    print("="*60)
    print("Latency Tracker Tests")
    print("="*60)
    
    test_latency_recording()
    print("✓ Test 1: Latency recording passed")
    
    test_best_venues()
    print("✓ Test 2: Best venue selection passed")
    
    print("\n✅ All latency tracker tests passed!")

if __name__ == "__main__":
    main()
