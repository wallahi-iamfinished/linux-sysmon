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
