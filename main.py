import os
from monitor.cpu import get_cpu_summary
from monitor.ram import get_ram_usage, get_swap_usage
from monitor.disk import get_disk_usage
from monitor.processes import get_processes, get_process_count, get_process_states
from monitor.users import get_logged_in_users, get_user_count
from monitor.sysinfo import get_full_summary
from utils.formatter import (make_bar, format_header, color_by_percent, format_process_table, format_user_table)

def clear_screen():
    os.system('clear')

def display_sysinfo(info):
    print(format_header("System Information"))
    print(f"  Hostname : {info['hostname']}")
    print(f"  OS       : {info['os']['os_name']} {info['os']['os_version']}")
    print(f"  Kernel   : {info['os']['release']}")
    print(f"  Arch     : {info['os']['machine']}")
    print(f"  Uptime   : {info['uptime']['uptime_str']}")
    print(f"  Boot time: {info['uptime']['boot_time']}")
    load = info['load']
    print(f" Load avg : {load['1min']} (1m)  "
          f"{load['5min']} (5m)  {load['15min']} (15m)")
    print()

def display_cpu(cpu):
    print(format_header("CPU Usage"))
    bar = make_bar(cpu['usage_percent'])
    colored = color_by_percent(cpu['usage_percent'], bar)
    print(f"   Overall     : {colored}")
    print(f"   Cores       : {cpu['physical_cores']} physical  /{cpu['logical_cores']} logical")
    if cpu['frequency_ghz']:
        print(f"   Frequency : {cpu['frequency_ghz']} GHz")
        print()
        
    print("  Per Core:")
    for i, usage in enumerate(cpu['per_core']):
        bar = make_bar(usage, width = 15)
        colored = color_by_percent(usage, bar)
        print(f"   Core {i}  : {colored}")
    print()

def display_ram(ram, swap):
    print(format_header("RAM Usage"))
    bar = make_bar(ram['percent'])
    colored = color_by_percent(ram['percent'], bar)
    print(f"   Usage    : {colored}")
    print(f"   Total    : {ram['total_gb']} GB")
    print(f"   Used     : {ram['used_gb']} GB")
    print(f"   Available: {ram['available_gb']} GB")
    print()

    if swap['total_gb'] > 0:
        print(f"   Swap    : {make_bar(swap['percent'], width = 15)} "
        f"({swap['used_gb']} / {swap['total_gb']} GB)")
    print()

def display_disk(disks):
    print(format_header("Disk Usage"))
    for d in disks:
        bar = make_bar(d['percent'])
        colored = color_by_percent(d['percent'], bar)
        print(f"  {d['mountpoint']:<12}: {colored}")
        print(f"  {'':12}  {d['used_gb']} GB used / {d['total_gb']} GB total [{d['fstype']}]")
    print()
    
def display_processes(processes):
    print(format_header(f"Top Processes (total: {get_process_count()})"))
    print(format_process_table(processes))
    print()

    states = get_process_states()
    state_str = "  States: "
    for state, count in sorted(states.items()):
        state_str += f"{state}={count} "
    print(state_str)
    print()

def display_users(users):
    print(format_header(f"Logged-in Users  (total: {get_user_count()})"))
    print(format_user_table(users))
    print() 

def main():
    clear_screen()

    sysinfo  = get_full_summary()
    cpu      = get_cpu_summary()
    ram      = get_ram_usage()
    swap     = get_swap_usage()
    disk     = get_disk_usage()
    processes= get_processes(sort_by="cpu", limit=10)
    users    = get_logged_in_users()

    print("=" * 45)
    print("       Linux System Monitor - Phase 3")
    print("=" * 45)
    print()

    display_sysinfo(sysinfo)
    display_cpu(cpu)
    display_ram(ram, swap)
    display_disk(disk)
    display_processes(processes)
    display_users(users)

    print("=" * 45)


if __name__ == "__main__":
    main()

    

