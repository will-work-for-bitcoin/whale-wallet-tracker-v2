#!/usr/bin/env python3
"""
Whale Wallet Tracker - Monitor large wallet movements and transactions
Tracks whale activity across major chains

BTC Tips: 1KPUa9Njq86NJwmwqVmdjZ4oC8eHrXKqf9
"""
import json
import urllib.request
import sys
from datetime import datetime

def get_recent_transactions(address, count=10):
    """Get recent transactions from mempool.space"""
    url = f"https://mempool.space/api/address/{address}/txs?limit={count}"
    req = urllib.request.Request(url, headers={'Accept': 'application/json'})
    with urllib.request.urlopen(req, timeout=10) as response:
        return json.loads(response.read())

def display_whale_tracker():
    """Display whale tracking dashboard"""
    print("=" * 70)
    print("WHALE WALLET TRACKER")
    print(f"Updated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print("=" * 70)
    
    whales = [
        {"name": "Satoshi", "address": "1A1zP1eP5QGefi2DMPTfTL5SLmv7DivfNa"},
        {"name": "Bitcoin Core", "address": "bc1qxy2kgdygjrsqtzq2n0yrf2493p83kkfjzp09h4"},
    ]
    
    for whale in whales:
        print(f"\n🐋 {whale['name']} ({whale['address'][:20]}...)")
        try:
            txs = get_recent_transactions(whale['address'])
            if txs:
                print(f"  Recent transactions: {len(txs)}")
                for tx in txs[:3]:
                    print(f"    - {tx.get('status', {}).get('block_height', 'Pending')}")
            else:
                print(f"  No recent transactions")
        except Exception as e:
            print(f"  Error: {e}")
    
    print(f"\nBTC Tips: 1KPUa9Njq86NJwmwqVmdjZ4oC8eHrXKqf9")

def main():
    display_whale_tracker()

if __name__ == "__main__":
    main()
