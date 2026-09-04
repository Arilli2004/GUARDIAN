import sys
import os

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..')))
from database.queries import get_abuse_ring_context, get_device_history

def calculate_exposure(order_id, order_amount, customer_id, device_id):
    """Calculates potential financial exposure based on relationships and rings."""
    exposure = {
        "current_order": float(order_amount),
        "linked_orders": 0.0,
        "potential_exposure": float(order_amount)
    }
    
    # 1. Ring Exposure
    ring = get_abuse_ring_context(customer_id)
    if ring:
        exposure['potential_exposure'] = float(ring['estimated_exposure'])
        exposure['linked_orders'] = exposure['potential_exposure'] - exposure['current_order']
        return exposure
        
    # 2. Local Device Network Exposure
    device_orders = get_device_history(device_id)
    if len(device_orders) > 1:
        # Sum suspicious looking related orders (simplification)
        linked_amount = sum([float(o['amount']) for o in device_orders if o['order_id'] != order_id])
        exposure['linked_orders'] = linked_amount
        exposure['potential_exposure'] = exposure['current_order'] + linked_amount
        
    return exposure
