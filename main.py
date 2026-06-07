from monitor.sysinfo import get_uptime_readable, get_kernel_version, get_load_average, get_cpu_model

print("=" * 40)
print("    LINUX SYSTEM MONITOR - Phase 1")
print("=" * 40)

print(f"Kernel   : {get_kernel_version()}")
print(f"Uptime   : {get_uptime_readable()}")

load = get_load_average()
print(f"Load   : {load['1min']} (1m)  {load['5min']} (5m)  {load['15min']} (15m)")

print(f"CPU Model  : {get_cpu_model()}")

print("=" * 40)