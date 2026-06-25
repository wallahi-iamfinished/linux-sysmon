def make_bar(percent, width = 25):
    """
    Builds a visual progress bar for any percentage.

    How it works:
    - filled = how many blocks to draw based on percent
    - empty  = remaining blocks
    - We use '█' for filled and '░' for empty
    """
    filled   = int(width * percent / 100)
    empty    = width - filled
    bar      = '█' * filled + '░' * empty
    return f"[{bar}] {percent:>5.1f}%"

def format_header(title):
    """
    Prints a section header.
    Example: --- CPU Usage -------------------
    """
    line = f"--{title}" + "-" * (38 -  len(title))
    return line

def color_by_percent(percent, text):
    """
    Wraps text in ANSI color codes based on severity.
    Green    = below 60% (healthy)
    Yellow   = 60% to 80% (watch it)
    Red      = above 80% (warning)

    ANSI codes are special character sequences that terminals 
    interpret as color instructions - not actual characters.
    \033[92m = green, \033[93m = yellow, \033[91m =red
    \033[0m = reset back to default color
    """
    if percent < 60:
        return f"\033[92m{text}\033[0m"
    elif percent < 80:
        return f"\033[93m{text}\033[0m"
    else:
        return f"\033[91m{text}\033[0m"

def format_process_table(processes):
    """
    Formats a list of process dicts into a readable table.
    We use f-string width specifiers to align columns:
    {value:<6}  = left-align in a 6 -character wide column
    {value:>6}  = right-align in a 6-character wide column
    """

    header  = (f" {'PID':<7} {'NAME':<22} {'CPU':>6}" 
              f" {'MEM%':>6} {'STATUS':<10} {'USER':<12}")
    divider = " " + "-" * 67

    rows = [header, divider]

    for p in processes:
        
        name = p['name'][:20] if len(p['name']) > 20 else p['name']
        row  = (f"  {p['pid']:<7} {name:<22} " 
                f"{p['cpu_percent']:>6.1f} {p['memory_percent']:>6.1f} "
                f"{p['status']:<10} {(p['username'] or ' ')[:10]:<12}")
        rows.append(row)

    return "\n".join(rows)

def format_user_table(users):
    """
    Formats logged-in users into a readable table.
    """
    if not users:
        return " No users currently logged in."

    header  = f"  {'USER':<15} {'TERMINAL':<12} {'FROM':<18} {'LOGIN TIME'}"
    divider = " " + "-" * 55
    rows    = [header, divider]

    for u in users:
        row = (f" {u['username']:<15} {u['terminal']:<12} "
                f"{u['host']:<18} {u['login_time']}")
        rows.append(row)

    return "\n".join(rows)