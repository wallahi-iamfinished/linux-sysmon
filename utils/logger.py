import datetime
import os

def log_alert(message, log_dir="logs", log_file="sysmon.log"):
    """
    Appends a timestamped alert to logs/sysmon.log
    Creates the logs/ folder automatically if doesn't exist.

    open() modes:
    "r" = read only
    "w" = write (wipes file first - NOT what we want here)
    "a" = append (adds to end of file - perfect for logs)
    """

    os.makedirs(log_dir, exist_ok=True)
    filepath  = os.path.join(log_dir, log_file)
    timestamp = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    line      = f"[{timestamp}] {message}\n"

    with open(filepath, "a") as f:
        f.write(line)

def log_info(message, log_dir = "logs", log_file = "history.log"):
    """
    Logs every reading to history.log - not just alert.
    Used by the --log-all flag (mini.challenge).
    """
    os.makedirs(log_dir, exist_ok=True)
    filepath  = os.path.join(log_dir, log_file)
    timestamp = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    line      = f"[{timestamp}] {message}\n"

    with open(filepath, "a") as f:
        f.write(line)

