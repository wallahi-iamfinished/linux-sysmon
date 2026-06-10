import psutil

def bytes_to_gb(bytes_value):
    """
    Converts bytes to gigabytes, rounded to 2 decimal places.
    1 GB = 1024^3 bytes = 1,073,741,824 bytes.
    We use 1024-based conversion(GiB) - same as what Linux reports.
    """
    return round(bytes_value / (1024 ** 3), 2)

def get_ram_usage():
    """
    Returns a dictionary with RAM stats.

    total    : total physical RAM installed
    used     : RAM currently in use by processes
    available: RAM that can be given to processes immediately
    free     : RAM not being used at all (usually small - Linux catches aggresively)
    percent  : (used / total) * 100

    IMPORTANT : 'available' is NOT the same as 'free'.
    Linux uses free RAM as disk cache to speed things up.
    'available' includes that cache (it can be reclaimed).
    'free' is truly untouched RAM - usually a small number.
    watch 'available' and 'percent', not 'free'
    """
    mem = psutil.virtual_memory()
    return{
        "total_gb"     : bytes_to_gb(mem.total),
        "used_gb"      : bytes_to_gb(mem.used),
        "available_gb" : bytes_to_gb(mem.available),
        "free_gb"      : bytes_to_gb(mem.free),
        "percent"      : mem.percent
    }

def get_swap_usage():
    """
    Swap is disk space used as overflow RAM.
    When physical RAM fills up , Linux moves less-used data to swap.
    High swap usage = your system is under memeory pressure.
    """
    swap = psutil.swap_memory()
    return{
        "total_gb"    : bytes_to_gb(swap.total),
        "used_gb"     : bytes_to_gb(swap.used),
        "free_gb"     : bytes_to_gb(swap.free),
        "percent"     : swap.percent
    }