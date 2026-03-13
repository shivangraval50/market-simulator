#!/usr/bin/env python3
"""
Throughput benchmark for routing system
Measures maximum routing decisions per second
"""

import sys
import os
sys.path.insert(0, os.path.dirname(os.path.dirname(__file__))

from router.smart_router import SmartOrderRouter
from venues.venue import create_realistic_venues
import time
import numpy as np

def benchmark_routing_throughput(num_orders: int = 100000):
    """Benchmark pure routing throughput"""
    print("="*60)
    print("Routing Throughput Benchmark")
    print("="*60)
    
    print(f"\nBenchmarking {num_orders:,} routing decisions...")
    
    venues = create_realistic_venues()
    router = SmartOrderRouter(venues)
    
    # Warm up
    for _ in range(1000):
        router.route_order(100, 0.5, method="smart")
    
    # Benchmark
    start_time = time.time()
    
    for i in range(num_orders):
        order_size = np.random.randint(10, 1000)
        urgency = np.random.random()
        router.route_order(order_size, urgency, method="smart")
    
    elapsed = time.time() - start_time
    throughput = num_orders / elapsed
    
    print(f"\n📊 Results:")
    print(f"  Total decisions: {num_orders:,}")
    print(f"  Time: {elapsed:.3f}s")
    print(f"  Throughput: {throughput:,.0f} decisions/second")
    print(f"  Avg time per decision: {elapsed/num_orders*1_000_000:.2f} μs")
    
    if throughput >= 100000:
        print(f"\n  ✅ Excellent: {throughput:,.0f} decisions/sec")
    
    return throughput

if __name__ == "__main__":
    benchmark_routing_throughput()
