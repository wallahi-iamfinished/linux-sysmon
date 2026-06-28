# Linux System Monitor

![Version](https://img.shields.io/badge/version-1.0.0-blue)
![Python](https://img.shields.io/badge/python-3.8+-green)
![Platform](https://img.shields.io/badge/platform-Linux-orange)

A modular real-time command-line system monitor built in Python for Linux.
Monitors CPU, RAM, disk usage, running processes, logged-in users, and system
information with configurable alerts and auto-refresh support.

---

## Features

- CPU usage — overall and per core with visual progress bars
- RAM and swap usage
- Disk usage across all mounted partitions
- Top processes ranked by CPU or memory
- Logged-in users with login time
- System info — hostname, OS, kernel, uptime, load average
- Configurable alert thresholds via config.json
- Auto-refresh mode with Ctrl+C to stop
- Alert logging to logs/sysmon.log

---

## Project Structure

```text
linux-sysmon/
├── main.py
├── config.json
├── requirements.txt
├── monitor/
│   ├── cpu.py
│   ├── ram.py
│   ├── disk.py
│   ├── processes.py
│   ├── users.py
│   ├── sysinfo.py
│   └── alerts.py
└── utils/
    ├── formatter.py
    └── logger.py
```

---

## Installation

**Requirements:** Python 3.8+, Linux/Ubuntu

```bash
# Clone the repository
git clone https://github.com/wallahi-iamfinished/linux-sysmon.git
cd linux-sysmon

# Create and activate virtual environment
python3 -m venv venv
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt
```

---

## Usage

```bash
# Show everything
python3 main.py

# Show specific sections
python3 main.py --cpu
python3 main.py --ram --disk
python3 main.py --procs --sort memory

# Enable alerts
python3 main.py --all --alerts

# Auto-refresh every 5 seconds
python3 main.py --all --refresh 5

# Full monitoring with alerts and logging
python3 main.py --all --alerts --log-all --refresh 5

# Show help
python3 main.py --help

# Show version
python3 main.py --version
```

---

## Configuration

Edit `config.json` to change alert thresholds:

```json
{
  "thresholds": {
    "cpu": 80,
    "ram": 85,
    "disk": 90
  },
  "refresh_interval": 5,
  "top_processes": 10
}
```

---

## Demo Output

```text
=============================================
       Linux System Monitor - Phase 4
=============================================

--System Information--------------------
  Hostname  : Ubuntu
  OS        : Ubuntu 26.04 LTS (Resolute Raccoon)
  Kernel    : 7.0.0-22-generic
  Arch      : x86_64
  Uptime    : 0d 01h 12m 11s
  Boot time : 2026-06-28 07:30:59
  Load avg  : 0.46 (1m)  0.43 (5m)  0.23 (15m)

--CPU Usage-----------------------------
  Overall   : [░░░░░░░░░░░░░░░░░░░░░░░░░]   1.0%
  Cores     : 6 physical / 6 logical
  Frequency : 2.69 GHz

  Per core:
   Core 0  : [░░░░░░░░░░░░░░░]   2.0%
   Core 1  : [░░░░░░░░░░░░░░░]   0.0%
   Core 2  : [░░░░░░░░░░░░░░░]   1.0%
   Core 3  : [░░░░░░░░░░░░░░░]   0.0%
   Core 4  : [░░░░░░░░░░░░░░░]   1.0%
   Core 5  : [░░░░░░░░░░░░░░░]   0.0%

--RAM Usage-----------------------------
  Usage     : [██████░░░░░░░░░░░░░░░░░░░]  24.4%
  Total     : 7.06 GB
  Used      : 1.72 GB
  Available : 5.34 GB

--Disk Usage----------------------------
  /         : [██████████░░░░░░░░░░░░░░░]  42.8%
              11.96 GB used / 29.49 GB total [ext4]

--Top Processes by CPU (total: 291)-----
  PID     NAME                 CPU%   MEM% STATUS     USER
  ----------------------------------------------------------------
  3694    gnome-shell           3.1    5.9 sleeping   mehulinux
  4890    ptyxis                1.0    3.7 sleeping   mehulinux
  5275    python3               0.6    0.3 running    mehulinux
  89      kworker/u29:1         0.3    0.0 idle       root
  5163    code                  0.3    1.6 sleeping   mehulinux
  230     kworker/0:2           0.1    0.0 idle       root
  2092    VBoxDRMClient         0.1    0.0 sleeping   root
  2094    VBoxService           0.1    0.1 sleeping   root
  5072    code                  0.1    1.1 sleeping   mehulinux
  1       systemd               0.0    0.2 sleeping   root

--Logged-in Users (total: 0)------------
  No users currently logged in.

=============================================
```

---

## What I Learned

- Linux exposes system data as files in /proc — psutil reads these automatically
- How to structure a Python project into modules
- argparse for building professional CLI tools
- Exception handling for unstable data (NoSuchProcess, AccessDenied)
- Git workflow and project documentation

---

## Author

**Mehul Mirdwal**
[GitHub](https://github.com/wallahi-iamfinished)
[LinkedIn](https://www.linkedin.com/in/mehul-mirdwal-04b927343/)