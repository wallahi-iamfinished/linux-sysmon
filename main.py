import os
import json
import time
import argparse


from monitor.cpu       import get_cpu_summary
from monitor.ram       import get_ram_usage, get_swap_usage
from monitor.disk      import get_disk_usage
from monitor.processes import get_processes, get_process_count, get_process_states
from monitor.users     import get_logged_in_users, get_user_count
from monitor.sysinfo   import get_full_summary
from monitor.alerts    import check_alerts
from utils.formatter   import (make_bar, format_header, color_by_percent,
                                format_process_table, format_user_table)
from utils.logger      import log_alert, log_info

def load_config():
    """
    Reads config.json from the project root.
    json.load() converts the JSON text into a python dictionary.
    """
    with open("config.json") as f:
        return json.load(f)

def parse_args():
    """argparse reads sys.argv (what the user typed after python3 main.py)
    and converts flags into a clean Namespace object.

    action="store_true" means:
    --cpu present  -> args.cpu =True
    --cpu absent   -> args.cpu =False
    No value needed after the flag.


    type=int means:
    --refresh 5 -> args.refresh = 5 (integer, not string "5")
    """
    parser = argparse.ArgumentParser(
        description = "Linus System Monitor - monitors CPU, RAM, disk, processes and users"
    )
    parser.add_argument("--all",     action="store_true", help="Show all sections")
    parser.add_argument("--cpu",     action="store_true", help="Show CPU usage")
    parser.add_argument("--ram",     action="store_true", help="Show RAM usage")
    parser.add_argument("--disk",    action="store_true", help="Show disk usage")
    parser.add_argument("--procs",   action="store_true", help="Show top processes")
    parser.add_argument("--users",   action="store_true", help="Show logged-in users")
    parser.add_argument("--sysinfo", action="store_true", help="Show system information")
    parser.add_argument("--alerts",  action="store_true", help="Enable threshold alerts")
    parser.add_argument("--log-all", action="store_true", help="Log every reading to history.log")
    parser.add_argument("--refresh", type=int, default=0,
                        help="Auto-refresh every N seconds (e.g. --refresh 5)")
    parser.add_argument("--sort",    choices=["cpu", "memory"],
                                     default="cpu",
                                     help="Sort processes by cpu or memory"
    )
    return parser.parse_args()

def display_sysinfo(info):
    print(format_header("System Information"))
    print(f"  Hostname  : {info['hostname']}")
    print(f"  OS        : {info['os']['os_name']} {info['os']['os_version']}")
    print(f"  Kernel    : {info['os']['release']}")
    print(f"  Arch      : {info['os']['machine']}")
    print(f"  Uptime    : {info['uptime']['uptime_str']}")
    print(f"  Boot time : {info['uptime']['boot_time']}")
    load = info['load']
    print(f"  Load avg : {load['1min']} (1m)  "
          f"{load['5min']} (5m)  {load['15min']} (15m)")
    print()

def display_cpu(cpu):
    print(format_header("CPU Usage"))
    bar     = make_bar(cpu['usage_percent'])
    colored = color_by_percent(cpu['usage_percent'], bar)
    print(f" Overall   : {colored}")
    print(f" Cores     : {cpu['physical_cores']} physical / "
          f"{cpu['logical_cores']} logical")
    if cpu['frequency_ghz']:
        print(f" Frequency : {cpu['frequency_ghz']} GHz")
        print()
        print("  Per core:")
        for i, usage in enumerate(cpu['per_core']):
            bar    = make_bar(usage, width=15)
            colored = color_by_percent(usage, bar)
            print(f"   Core {i}  : {colored}")
        print()

def display_ram(ram, swap):
    print(format_header("RAM Usage"))
    bar     = make_bar(ram['percent'])
    colored = color_by_percent(ram['percent'], bar)
    print(f"  Usage     : {colored}")
    print(f"  Total     : {ram['total_gb']} GB")
    print(f"  Used      : {ram['used_gb']} GB")
    print(f"  Available : {ram['available_gb']} GB")
    if swap['total_gb'] > 0:
        print(f" Swap     : {make_bar(swap['percent'], width = 15)}  " 
              f"({swap['used_gb']} / {swap['total_gb']} GB)")
    print()

def display_disk(disks):
    print(format_header("Disk Usage"))
    for d in disks:
        bar     = make_bar(d['percent'])
        colored = color_by_percent(d['percent'], bar)
        print(f"   {d['mountpoint']:<12}: {colored}")
        print(f"   {'':12}  {d['used_gb']} GB used / "
            f"{d['total_gb']} GB total [{d['fstype']}]")
    print()

def display_processes(processes, total, sort_by):
    print(format_header(f"Top Processes by {sort_by.capitalize()} (total: {total})"))
    print(format_process_table(processes))
    print()

def display_users(users):
    print(format_header(f"Logged-in Users (total: {get_user_count()})"))
    print(format_user_table(users))
    print()

def display_alerts(warnings):
    if warnings:
        print(format_header("Alerts"))
        for w in warnings:
            print(f" \033[91m⚠ WARNING:  {w}\033[0m")
        print()


def run_once(args, config):
    """
    Collects all data then display selected sections.

    show_all logic:
    If the user typed NO section flags at all -> show everything.
    If they typed at least one flag -> show only those sections.
    """

    sysinfo    = get_full_summary()
    cpu        = get_cpu_summary()
    ram        = get_ram_usage()
    swap       = get_swap_usage()
    disks      = get_disk_usage()
    processes  = get_processes(sort_by=args.sort, limit=config['top_processes'])
    users      = get_logged_in_users()
    total      = get_process_count()

    no_section_flags = not any([
        args.cpu, args.ram, args.disk,
        args.procs, args.users, args.sysinfo
    ])
    show_all = args.all or no_section_flags

    print("=" * 45)
    print("     Linux System Monitor - Phase 4")
    print("=" * 45)
    print()

    if show_all or args.sysinfo:
        display_sysinfo(sysinfo)
    if show_all or args.cpu:
        display_cpu(cpu)
    if show_all or args.ram:
        display_ram(ram, swap)
    if show_all or args.disk:
        display_disk(disks)
    if show_all or args.procs:
        display_processes(processes, total, args.sort)
    if show_all or args.users:
        display_users(users)

    if args.alerts:
        disk_percent  = disks[0]['percent'] if disks else 0
        warnings      = check_alerts(
            cpu['usage_percent'],
            ram['percent'],
            disk_percent,
            config['thresholds']
        )
        display_alerts(warnings)


        for w in warnings:
            log_alert(w)

    if args.log_all:
        log_info(
            f"CPU={cpu['usage_percent']}% "
            f"RAM={ram['percent']}% "
            f"DISK={disks[0]['percent'] if disks else 0}%"
        )

    print("=" * 45)


def main():
    args   = parse_args()
    config = load_config()

    if args.refresh > 0:

        try:
            while True:
                os.system('clear')
                run_once(args, config)
                print(f"\n Refreshing every {args.refresh}s - press Ctrl+C to stop")
                time.sleep(args.refresh)
        except KeyboardInterrupt:
            print("\n\n Monitor stopped. Goodbye.")
    else:
        run_once(args, config)

if __name__ == "__main__":
    main()