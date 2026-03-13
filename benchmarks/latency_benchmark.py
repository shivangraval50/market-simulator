#!/usr/bin/env python3
"""
Latency benchmark - measure decision latency distribution
"""

import sys
import os
sys.path.insert(0, os.path.dirname(os.path.dirname(__file__)))

from router.smart_router import SmartOrderRouter
from venues.venue import create_realistic_venues
import time
import numpy as np

def benchmark_decision_latency(num_samples: int = 10000):
    """Measure routing decision latency"""
    print("="*60)
    print("Routing Decision Latency Benchmark")
    print("="*60)
    
    venues = create_realistic_venues()
    router = SmartOrderRouter(venues)
    
    latencies = []
    
    print(f"\nMeasuring {num_samples:,} routing decisions...")
    
    for _ in range(num_samples):
        start = time.perf_counter()
        
        router.route_order(
            order_size=np.random.randint(10, 1000),
            urgency=np.random.random(),
            method="smart"
        )
        
        end = time.perf_counter()
        latencies.append((end - start) * 1_000_000)  # Convert to μs
    
    # Statistics
    latencies = np.array(latencies)
    
    print(f"\n📊 Latency Statistics (microseconds):")
    print(f"  Mean: {np.mean(latencies):.2f} μs")
    print(f"  Median: {np.median(latencies):.2f} μs")
    print(f"  P95: {np.percentile(latencies, 95):.2f} μs")
    print(f"  P99: {np.percentile(latencies, 99):.2f} μs")
    print(f"  Max: {np.max(latencies):.2f} μs")
    
    if np.percentile(latencies, 99) < 100:
        print(f"\n  ✅ P99 < 100μs - Excellent low-latency performance")

if __name__ == "__main__":
    benchmark_decision_latency()
