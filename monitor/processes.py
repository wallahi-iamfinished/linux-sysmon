import psutil



def get_processes(sort_by = "cpu", limit = 10):
    """
    Returns the top 10 processes sorted by CPU and memory usage.

    sort_by :  CPU
    limit    : how many processes to return (default 10)
    
    How process_iter works:
    - We pass a list of attributes we want psutil to fetch for each process
    - This is more efficient than fetching everything
    - proc.info is a dict with those attributes
    """
    processes = []

    for proc in psutil.process_iter(['pid', 'name', 'cpu_percent',
                                     'memory_percent', 'status', 'username']):
        try: 
            info = proc.info

            if not info['name']:
                continue

            info['cpu_percent']     = round(info['cpu_percent'] or 0, 2)
            info['memory_percent']  = round(info['memory_percent'] or 0, 2)

            processes.append(info)

        except(psutil.NoSuchProcess, psutil.AccessDenied):
            continue

    if sort_by == "memory":
        processes.sort(key = lambda p: p['memory_percent'], reverse = True)
    else:
        processes.sort(key = lambda p: p['cpu_percent'], reverse = True)

    return processes[:limit]

def get_top_memory_processes(limit=5):
    return get_processes(sort_by="memory", limit = limit)

def get_process_count():
    """
    Returns total number of running processes on the system.
    simple but useful - shows overalll system load at a glance.
    """
    return len(psutil.pids())

def get_process_states():
    """
    Returns a count of processes grouped by state.

    Common Linux process states:
    R = running    (actively using CPU right now)
    S = sleeping   (waiting for something - most processes are here)
    D = disk sleep (waiting for disk I/O - high D count = disk bottleneck)
    Z = zombie     (finished but parent hasnt cleaned it up yet)
    T = stopped    (paused by user or debugger)

    High zombie count = something is wrong with parent process.
    """
    states = {}
    for proc in psutil.process_iter(['status']):
        try:
            status = proc.info['status']
            states[status] = states.get(status, 0) + 1
        except (psutil.NoSuchProcess, psutil.AccessDenied):
            continue

    return states
        
           