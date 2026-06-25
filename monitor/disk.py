import psutil

def bytes_to_gb(bytes_value):
    return round(bytes_value / (1024 ** 3), 2)

def get_disk_usage():
    """
    Returns a list of dicts - one per mounted partition.
    We skip partition that have 0 bytes total (virtual/system mounts).
    Example of real partitions: /  /boot  /home
    Example of virtual mounts to skip:  /sys/fs/cgroup  /dev/pts
    """
    partitions = psutil.disk_partitions()
    results = []

    for partition in partitions:
        try:
            if partition.fstype == "squashfs": 
                continue
                
            usage = psutil.disk_usage(partition.mountpoint)

            if usage.total == 0:
                continue

            results.append({
                "device"    : partition.device,
                "mountpoint": partition.mountpoint,
                "fstype"    : partition.fstype,
                "total_gb"  : bytes_to_gb(usage.total),
                "used_gb"   : bytes_to_gb(usage.used),
                "free_gb"   : bytes_to_gb(usage.free),
                "percent"   : usage.percent
            })

        except PermissionError:
            continue

    return results

def get_main_disk():
    """
    Returns usage for the root partitions '/' only.
    Useful when only you want the main disk, not every partition.
    """
    usage = psutil.disk_usage('/')
    return {
        "total_gb"    : bytes_to_gb(usage.total),
        "used_gb"     : bytes_to_gb(usage.used),
        "free_gb"     : bytes_to_gb(usage.free),
        "percent"     : usage.percent
    } 

def get_disk_io():
    io = psutil.disk_io_counters()
    return {
        "read_gb"    : bytes_to_gb(io.read_bytes),
        "write_gb"   : bytes_to_gb(io.write_bytes),
    }