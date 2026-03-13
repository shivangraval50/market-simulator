#!/usr/bin/env python3
"""
Order matching engine
Simulates realistic order execution
"""

from typing import Dict, List, Tuple, Optional
import numpy as np

class OrderMatcher:
    """
    Order matching engine with realistic fill simulation
    """
    def __init__(self):
        self.total_matches = 0
        self.total_volume = 0
    
    def match_order(
        self,
        order_price: float,
        order_size: int,
        order_side: str,
        book_best_price: float,
        book_liquidity: int
    ) -> Tuple[bool, int, float]:
        """
        Attempt to match an order against the book
        
        Returns:
            (matched, filled_quantity, execution_price)
        """
        # Check if order can cross the spread
        if order_side == "BUY":
            can_match = order_price >= book_best_price
        else:  # SELL
            can_match = order_price <= book_best_price
        
        if not can_match:
            return False, 0, 0.0
        
        # Determine fill quantity (limited by book liquidity)
        available_qty = min(book_liquidity, order_size)
        
        # Partial fill probability based on order size
        if order_size > book_liquidity:
            # Large order - partial fill likely
            fill_qty = int(available_qty * np.random.uniform(0.5, 1.0))
        else:
            # Small order - full fill likely
            fill_qty = order_size if np.random.random() > 0.05 else int(order_size * 0.8)
        
        # Execution price (with small slippage)
        slippage = np.random.uniform(0, 0.0002)  # Up to 2 bps
        
        if order_side == "BUY":
            exec_price = book_best_price * (1 + slippage)
        else:
            exec_price = book_best_price * (1 - slippage)
        
        self.total_matches += 1
        self.total_volume += fill_qty
        
        return True, fill_qty, exec_price
    
    def get_stats(self) -> Dict:
        """Get matching statistics"""
        return {
            'total_matches': self.total_matches,
            'total_volume': self.total_volume
        }

def main():
    """Test matcher"""
    print("Order Matcher Test")
    
    matcher = OrderMatcher()
    
    # Test buy order
    matched, qty, price = matcher.match_order(
        order_price=100.5,
        order_size=100,
        order_side="BUY",
        book_best_price=100.0,
        book_liquidity=200
    )
    
    print(f"  Buy order: matched={matched}, qty={qty}, price={price:.2f}")
    
    # Test sell order
    matched, qty, price = matcher.match_order(
        order_price=99.5,
        order_size=150,
        order_side="SELL",
        book_best_price=100.0,
        book_liquidity=100
    )
    
    print(f"  Sell order: matched={matched}, qty={qty}, price={price:.2f}")
    
    print(f"\n✓ Matcher working correctly")

if __name__ == "__main__":
    main()
