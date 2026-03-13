#!/usr/bin/env python3
"""
Test venue functionality
"""

import sys
import os
sys.path.insert(0, os.path.dirname(os.path.dirname(__file__)))

from venues.venue import Venue, VenueCharacteristics, create_realistic_venues

def test_venue_creation():
    """Test single venue creation"""
    vc = VenueCharacteristics("TEST", 100, 20, 0.9, 0.95, 0.3)
    venue = Venue(vc)
    
    assert venue.name == "TEST"
    assert venue.base_latency_us == 100
    assert venue.total_orders == 0

def test_venue_fill():
    """Test order fills"""
    vc = VenueCharacteristics("TEST", 100, 20, 0.9, 0.95, 0.3)
    venue = Venue(vc)
    
    # Execute orders
    fills = 0
    for _ in range(100):
        filled, latency = venue.attempt_fill(order_size=50)
        if filled:
            fills += 1
    
    # Should have some fills
    assert fills > 0
    assert venue.total_orders == 100
    assert venue.get_fill_rate() > 0

def test_realistic_venues():
    """Test creating all 8 venues"""
    venues = create_realistic_venues()
    
    assert len(venues) == 8
    assert all(isinstance(v, Venue) for v in venues)
    assert all(v.base_latency_us > 0 for v in venues)

def main():
    """Run all venue tests"""
    print("="*60)
    print("Venue Tests")
    print("="*60)
    
    test_venue_creation()
    print("✓ Test 1: Venue creation passed")
    
    test_venue_fill()
    print("✓ Test 2: Venue fills passed")
    
    test_realistic_venues()
    print("✓ Test 3: Realistic venues passed")
    
    print("\n✅ All venue tests passed!")

if __name__ == "__main__":
    main()
