import os
from monitor.cpu import get_cpu_summary
from monitor.ram import get_ram_usage, get_swap_usage
from monitor.disk import get_disk_usage
from utils.formatter import make_bar, format_header, color_by_percent

def clear_screen():
    os.system('clear')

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
    print(format_header("Disk_Usage"))
    for d in disks:
        bar = make_bar(d['percent'])
        colored = color_by_percent(d['percent'], bar)
        print(f"  {d['mountpoint']:<12}: {colored}")
        print(f"  {'':12}  {d['used_gb']} GB used / {d['total_gb']} GB total")
    print()

def main():
    clear_screen()
    print("=" * 45)
    print("       Linux System Monitor - Phase 2")
    print("=" * 45)
    print()

    cpu  = get_cpu_summary()
    ram  = get_ram_usage()
    swap = get_swap_usage()
    disk = get_disk_usage()

    display_cpu(cpu)
    display_ram(ram, swap)
    display_disk(disk)

if __name__ == "__main__":
    main()

    

