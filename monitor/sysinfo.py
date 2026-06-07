def get_uptime_raw():
    """
    Read /proc/uptime and returns the content.
    The file contains two numbers:
        - seconds since boot
        - seconds the CPU spent idle
    """
    with open("/proc/uptime", "r") as f:
        content = f.read()
    return content  

def get_uptime_seconds():
    """
    Returns system uptime as a float (seconds since boot)
    """
    content = get_uptime_raw()
    uptime_seconds = float(content.split()[0])
    return uptime_seconds

def get_uptime_readable():
    """
    converts raw seconds into human-readable string.
    Example: "3 days, 4:12:07"
    """
    total_seconds = int(get_uptime_seconds())
    days    = total_seconds// 86400
    hours   = (total_seconds % 86400) // 3600
    minutes = (total_seconds % 3600) // 60
    seconds = total_seconds % 60

    return f"{days} days, {hours:02d}:{minutes:02d}:{seconds:02d}"

def get_kernel_version():
    """
    Reads /proc/version for kernel information.
    """
    with open("/proc/version", "r")as f:
        content = f.read()
    parts = content.split()
    return f"{parts[0]} {parts[1]} {parts[2]}"

def get_load_average():
    """
    Reads /proc/loadavg.
    Returns the 1-min, 5-min, and 15-min load averages.
    Load average = how many processes were waiting for CPU on avg.
    A value below your CPU core count = healthy
    A value above your CPU core count = system is under pressure.
    """
    with open("/proc/loadavg", "r") as f:
        content = f.read()

    parts = content.split()
    return {
        "1min": float(parts[0]),
        "5min": float(parts[1]),
        "15min": float(parts[2])
    }

def get_cpu_model():
    with open("/proc/cpuinfo", "r")as f:
        for line in f:
            if line.startswith("model name"):
                parts = line.split(":")
                cpu_name = parts[1].strip()
                return cpu_name