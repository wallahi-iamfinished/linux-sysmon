import psutil

def get_cpu_usage():
    """
    Returns overall CPU usage as a percentage.
    interval=1 means psutil measures over 1 second - gives accurate reading.
    without interval = 1, the first call always returns 0.0
    """
    return psutil.cpu_percent(interval = 1)

def get_per_core_usage():
    """
    Returns a list of CPU usage percentages - one per core.
    Examples on a 4-machine: [23.1, 45.0, 12.3, 67.8]
    percpu=True tells psutil to measure each core seperately.
    """
    return psutil.cpu_percent(interval=1, percpu=True)

def get_cpu_count():
    """
    Returns two numbers:
    logical: Total threads(what the OS sees)
    Physical:actual hardware cores
    in most modern CPUs, logical = physical*2(due to hyperthreading)
    """
    logical = psutil.cpu_count(logical = True)
    physical = psutil.cpu_count(logical = False)
    return logical, physical

def get_cpu_frequency():
    """
    Returns current CPU frequency in GHz.
    .current is in MHz -we divide by 1000 to get GHz
    """
    freq = psutil.cpu_freq()
    if freq: 
        return round(freq.current / 1000, 2)
    return None

def get_cpu_summary():
    """
    Returns a dictionary with all CPU info in one place.
    This is what main.py will call - one function, all data.
    """
    logical, physical = get_cpu_count()
    return{
        "usage_percent" : get_cpu_usage(),
        "per_core"      : get_per_core_usage(),
        "logical_cores" : logical,
        "physical_cores": physical,
        "frequency_ghz" : get_cpu_frequency(),
    }