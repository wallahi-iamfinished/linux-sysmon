import psutil
import datetime

def get_logged_in_users():
    """
    Returns a list of currently logged_in users with formatted login time.

    Each user object from psutil has:
    .name    : username
    .terminal: which terminal they are on (pts/0, tty1, etc.)
    .host    : where the connected from (IP or hostname, empty if local)
    .started : login time as a unix timestamp (seconds since 1970)

    Terminal types:
    tty1-tty6 : physical terminal (sitting at the machine)
    pts/0     : pseudo-terminal (SSH session or terminal emulator)
    """
    users = []

    for user in psutil.users():
        login_time = datetime.datetime.fromtimestamp(user.started)
        login_str  = login_time.strftime("%Y-%m-%d %H:%M")

        users.append({
            "username"   : user.name,
            "terminal"   : user.terminal or "unknown",
            "host"       : user.host or "local",
            "login_time" : login_str
        })

    return users

def get_user_count():
    """
    Returns just the number of logged-in users.
    Useful for the summary header line.
    """
    return len(psutil.users())