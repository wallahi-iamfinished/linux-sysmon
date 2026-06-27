def check_alerts(cpu_percent, ram_percent, disk_percent, thresholds):
    """
    Compares live usage values to the thresholds defined in config.json
    Returns a lists of warning strings.
    If everything is below threshold, return an empty list[].
    """
    warnings = []

    if cpu_percent > thresholds['cpu']:
        warnings.append(
            f"CPU usage at {cpu_percent}%"
            f"(threshold: {thresholds['cpu']}%)"
        )

    if ram_percent > thresholds['ram']:
        warnings.append(
            f"RAM usage at {ram_percent}%"
            f"(threshold: {thresholds['ram']}%)"
        )

    if disk_percent > thresholds['disk']:
        warnings.append(
            f"Disk usage at {disk_percent}%"
            f"(threshold: {thresholds['disk']}%)"
        )

    return warnings