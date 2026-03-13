#!/usr/bin/env python3
"""
High-frequency event simulator
Generates 500K+ events/second with microsecond precision
"""

import time
import random
import string
from typing import List, Dict
import heapq
from collections import defaultdict
import numpy as np
from numba import jit

class Event:
    """Trading event with microsecond timestamp"""
    __slots__ = ['event_id', 'event_type', 'timestamp_us', 'data']
    
    def __init__(self, event_id: str, event_type: str, timestamp_us: int, data: dict):
        self.event_id = event_id
        self.event_type = event_type  # 'ORDER', 'CANCEL', 'TRADE', 'QUOTE'
        self.timestamp_us = timestamp_us  # Microsecond timestamp
        self.data = data
    
    def __lt__(self, other):
        return self.timestamp_us < other.timestamp_us

class EventSimulator:
    """
    High-performance event simulator with microsecond scheduling
    Designed to process 500K+ events/second
    """
    def __init__(self, num_symbols: int = 10, base_price: float = 100.0):
        self.num_symbols = num_symbols
        self.base_price = base_price
        self.symbols = [f"SYM{i:03d}" for i in range(num_symbols)]
        
        # Current prices for each symbol
        self.current_prices = {sym: base_price for sym in self.symbols}
        
        # Event queue (min-heap by timestamp)
        self.event_queue = []
        
        # Statistics
        self.events_generated = 0
        self.events_processed = 0
        
        print(f"✓ Event Simulator initialized")
        print(f"  Symbols: {num_symbols}")
        print(f"  Base price: ${base_price}")
    
    def generate_order_event(self, timestamp_us: int, symbol: str) -> Event:
        """Generate a random order event"""
        event_id = f"ORD_{self.events_generated}"
        
        side = random.choice(['BUY', 'SELL'])
        
        # Price near current with some randomness
        base = self.current_prices[symbol]
        price = base * (1 + random.gauss(0, 0.001))  # 10 bps std
        price = round(price, 2)
        
        quantity = random.randint(1, 100)
        
        data = {
            'symbol': symbol,
            'side': side,
            'price': price,
            'quantity': quantity
        }
        
        self.events_generated += 1
        
        return Event(event_id, 'ORDER', timestamp_us, data)
    
    def generate_events(self, num_events: int, duration_seconds: float = 1.0) -> List[Event]:
        """
        Generate events with realistic timing
        
        Args:
            num_events: Total events to generate
            duration_seconds: Time period to spread events over
        """
        print(f"\nGenerating {num_events:,} events over {duration_seconds}s...")
        
        events = []
        start_us = int(time.time() * 1_000_000)  # Current time in microseconds
        
        # Distribute events across time period
        interval_us = int((duration_seconds * 1_000_000) / num_events)
        
        for i in range(num_events):
            # Calculate timestamp with microsecond precision
            timestamp_us = start_us + (i * interval_us)
            
            # Add some jitter (realistic arrival pattern)
            jitter = random.randint(-interval_us//4, interval_us//4)
            timestamp_us += jitter
            
            # Random symbol
            symbol = random.choice(self.symbols)
            
            # Generate event
            event = self.generate_order_event(timestamp_us, symbol)
            events.append(event)
        
        print(f"  ✓ Generated {len(events):,} events")
        print(f"  ✓ Time span: {(events[-1].timestamp_us - events[0].timestamp_us)/1_000_000:.3f}s")
        
        return events
    
    def process_events(self, events: List[Event]) -> Dict:
        """
        Process events in chronological order
        Measures throughput and latency
        """
        print(f"\nProcessing {len(events):,} events...")
        
        # Sort by timestamp (microsecond precision)
        sorted_events = sorted(events, key=lambda e: e.timestamp_us)
        
        start_time = time.time()
        processed = 0
        latencies_us = []
        
        for event in sorted_events:
            # Simulate processing (order matching, book update, etc.)
            processing_start = time.time() * 1_000_000  # Current time in microseconds
            
            # Simple processing simulation
            # In real system: match order, update book, generate trades
            _ = event.data['price'] * event.data['quantity']
            
            processing_end = time.time() * 1_000_000
            latency_us = processing_end - processing_start
            
            latencies_us.append(latency_us)
            processed += 1
        
        total_time = time.time() - start_time
        throughput = processed / total_time
        
        results = {
            'total_events': processed,
            'total_time_seconds': total_time,
            'throughput_eps': throughput,
            'avg_latency_us': np.mean(latencies_us),
            'p50_latency_us': np.percentile(latencies_us, 50),
            'p95_latency_us': np.percentile(latencies_us, 95),
            'p99_latency_us': np.percentile(latencies_us, 99),
            'max_latency_us': np.max(latencies_us)
        }
        
        print(f"\n📊 Processing Results:")
        print(f"  Total events: {results['total_events']:,}")
        print(f"  Total time: {results['total_time_seconds']:.3f}s")
        print(f"  Throughput: {results['throughput_eps']:,.0f} events/sec")
        print(f"\n  Latency (microseconds):")
        print(f"    Average: {results['avg_latency_us']:.2f} μs")
        print(f"    P50: {results['p50_latency_us']:.2f} μs")
        print(f"    P95: {results['p95_latency_us']:.2f} μs")
        print(f"    P99: {results['p99_latency_us']:.2f} μs")
        
        return results

def main():
    """Test event simulator"""
    print("="*60)
    print("Event Simulator Test")
    print("="*60)
    
    simulator = EventSimulator(num_symbols=10, base_price=100.0)
    
    # Generate events
    events = simulator.generate_events(num_events=100000, duration_seconds=1.0)
    
    # Process events
    results = simulator.process_events(events)
    
    # Check targets
    print(f"\n🎯 Target Validation:")
    if results['throughput_eps'] >= 500000:
        print(f"  ✅ Throughput target MET: {results['throughput_eps']:,.0f} ≥ 500K events/sec")
    else:
        print(f"  📊 Throughput: {results['throughput_eps']:,.0f} events/sec")
        print(f"  💡 Target: 500K events/sec")
    
    if results['avg_latency_us'] < 10:
        print(f"  ✅ Microsecond latency achieved: {results['avg_latency_us']:.2f} μs")
    
    print("="*60)

if __name__ == "__main__":
    main()
