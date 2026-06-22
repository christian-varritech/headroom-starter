#!/usr/bin/env python3
"""
Basic headroom integration example.

Run this to see token compression in action.
"""

from headroom import compress

# Simulate a large log file
sample_log = """
2026-06-22 02:00:01 INFO  Starting application server on port 8080
2026-06-22 02:00:02 INFO  Connected to database postgresql://localhost:5432/app
2026-06-22 02:00:03 INFO  Loading configuration from /etc/app/config.yaml
2026-06-22 02:00:04 DEBUG Cache warmed with 15,234 entries
2026-06-22 02:00:05 INFO  Application ready to accept connections
2026-06-22 02:00:15 INFO  GET /api/users/123 200 45ms
2026-06-22 02:00:16 INFO  GET /api/users/456 200 38ms
2026-06-22 02:00:17 WARN  Slow query detected: SELECT * FROM orders WHERE... (2.3s)
2026-06-22 02:00:18 INFO  POST /api/orders 201 156ms
2026-06-22 02:00:19 ERROR Connection timeout to payment gateway (retry 1/3)
2026-06-22 02:00:21 ERROR Connection timeout to payment gateway (retry 2/3)
2026-06-22 02:00:23 ERROR Connection timeout to payment gateway (retry 3/3)
2026-06-22 02:00:24 ERROR Payment processing failed: all retries exhausted
2026-06-22 02:00:25 INFO  Fallback to queue: order #78901 queued for retry
""".strip() * 100  # Repeat to simulate large log

print(f"Original log size: {len(sample_log)} characters")
print(f"Estimated tokens: ~{len(sample_log) // 4:,}")

# Compress with log-optimized settings
compressed = compress(
    sample_log,
    target="debugging",
    ratio=0.35
)

print(f"\nCompressed size: {len(compressed)} characters")
print(f"Estimated tokens: ~{len(compressed) // 4:,}")
print(f"Compression ratio: {100 - (len(compressed) / len(sample_log) * 100):.1f}%")

print("\n--- Compressed Output ---")
print(compressed[:500] + "..." if len(compressed) > 500 else compressed)
