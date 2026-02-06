#!/usr/bin/env python3
"""
Test script to verify Modbus cable removal handling
Run this to test if the application handles cable removal without hanging
"""

import time
import threading
import sys
import os

# Add the project directory to Python path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from python_modbus_poller import PythonModbusPoller
from tags import TagManager

def test_cable_removal():
    """Test cable removal scenario"""
    print("=== Testing Modbus Cable Removal Handling ===")
    
    # Create a tag manager with some test tags
    tag_manager = TagManager()
    test_tags = [
        {'address': '1', 'type': 'coil', 'device': 'test'},
        {'address': '10001', 'type': 'discrete_input', 'device': 'test'},
        {'address': '30001', 'type': 'input_register', 'device': 'test'},
        {'address': '40001', 'type': 'holding_register', 'device': 'test'}
    ]
    tag_manager.tags = test_tags
    
    # Create poller with non-existent IP to simulate cable removal
    poller = PythonModbusPoller(
        ip="192.168.999.999",  # Non-existent IP
        port=502,
        tag_manager=tag_manager,
        poll_interval=0.5,
        ui_logger=lambda msg: print(f"[UI] {msg}")
    )
    
    print("Starting poller...")
    start_time = time.time()
    
    # Start poller in background
    poller.start()
    
    # Let it run for 10 seconds to test connection attempts
    print("Testing for 10 seconds - should not hang...")
    for i in range(10):
        time.sleep(1)
        elapsed = time.time() - start_time
        print(f"Elapsed: {elapsed:.1f}s - Poller should still be responsive")
        
        # Check if poller is still running
        if poller._thread and poller._thread.is_alive():
            print("✓ Poller thread is still running")
        else:
            print("✗ Poller thread died!")
            break
    
    print("Stopping poller...")
    poller.stop()
    
    total_time = time.time() - start_time
    print(f"Test completed in {total_time:.1f} seconds")
    
    if total_time < 15:  # Should complete quickly, not hang
        print("✅ SUCCESS: No hanging detected!")
        return True
    else:
        print("❌ FAILURE: Test took too long - possible hanging!")
        return False

if __name__ == "__main__":
    success = test_cable_removal()
    sys.exit(0 if success else 1)
