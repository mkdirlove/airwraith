# AirWraith

AirWraith is a Python 3 wireless auditing toolkit for Linux and rooted Termux environments. It wraps common Aircrack-ng workflow steps into a simple interactive menu.

## Features

- **WPS Attack** - Scan with `wash` and run `reaver` against a target BSSID.
- **WPA/WPA2 Capture** - Use `airodump-ng` to monitor and capture handshake traffic.
- **Offline Bruteforce** - Crack captured handshakes with `aircrack-ng` and a wordlist.
- **Install/Update** - Pull the latest repository copy and run the installer script.

## Requirements

- Python 3
- Linux/Termux environment with root privileges
- Wireless adapter capable of monitor mode
- Aircrack-ng suite tools installed (`airmon-ng`, `airodump-ng`, `aircrack-ng`, `wash`, `reaver`)

## Installation

```bash
git clone https://github.com/mkdirlove/WI-TOOLKIT.git
cd WI-TOOLKIT
chmod +x install.sh
./install.sh
```

## Usage

```bash
sudo python3 airwraith.py
```

If installed via `install.sh` on Termux:

```bash
sudo airwraith
```

## Preview

![AirWraith preview](1.png)

## Disclaimer

This project is for authorized security testing and educational use only. Only test networks and devices you own or have explicit permission to assess.

## Credits

Originally created by [mkdirlove](https://github.com/mkdirlove).
