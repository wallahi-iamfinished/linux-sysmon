import psutil
import platform
import socket
import datetime

def get_hostname():
    """
    Returns the machine's hostname.
    socket.gethostname() reads it directly from the kernel.
    same as running 'hostname' in the terminal.
    """
    return socket.gethostname()

def get_os_info():
    """
    Returns OS name, version and architecture.
    platform modules read from /etc/os-release and uname system call.
    """
    return { 
        "system"    : platform.system(),
        "release"   : platform.release(),
        "version"   : platform.version(),
        "machine"   : platform.machine(),
        "processor" : platform.processor(),
        "os_name"   : platform.freedesktop_os_release().get('NAME', 'Unknown'),
        "os_version": platform.freedesktop_os_release().get('VERSION', 'Unknown')
    }

def get_uptime():
    """
    Calculates system uptime from boot time.

    psutil.boot_time() returns a Unix timestamp (float).
    We substract it from now to get elapsed seconds.
    Then we break it into days, hours, minutes, seconds.
    """
    boot_timestamp = psutil.boot_time()
    boot_datetime  = datetime.datetime.fromtimestamp(boot_timestamp)
    now            = datetime.datetime.now()
    uptime_delta   = now - boot_datetime

    total_seconds  = int(uptime_delta.total_seconds())
    days           = total_seconds // 86400
    hours          = (total_seconds % 86400) // 3600 
    minutes        = (total_seconds % 3600) // 60
    seconds        = total_seconds % 60

    return {
        "boot_time"    : boot_datetime.strftime("%Y-%m-%d %H:%M:%S"),
        "uptime_str"   : f"{days}d {hours:02d}h {minutes:02d}m {seconds:02d}s",
        "total_seconds": total_seconds
    }

def get_load_average():
    """
    Returns 1, 5, and 15 minutes load averages.
    os.getloadavg() reads from /proc/loadavg - same as Phase 1.

    Rule of thumb: if load average > number of CPU cores, system is overloaded.
    """
    import os
    load = os.getloadavg()
    return {
        "1min" : round(load[0], 2),
        "5min" : round(load[1], 2),
        "15min": round(load[2], 2)
    }

def get_full_summary():
    """
    Returns everything in one call.
    main.py calls this once and passes the result to the display
    """

    return {
        "hostname"  : get_hostname(),
        "os"        : get_os_info(),
        "uptime"    : get_uptime(),
        "load"      : get_load_average()
    }

def get_core_count():
    with open("/proc/cpuinfo", "r")as f:
        count = 0
        for line in f:
            if line.startswith("processor"):
                count+= 1
    return count
