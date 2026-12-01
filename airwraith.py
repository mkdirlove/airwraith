#!/usr/bin/env python3
"""AirWraith - Wireless auditing toolkit for Linux/Termux environments."""

import os
import sys
from time import sleep


BANNER = r"""
    ___    _      __    __           _ __  __
   /   |  (_)____/ /   / /___ ______(_) /_/ /_
  / /| | / / ___/ / | / / __ `/ ___/ / __/ __ \
 / ___ |/ / /  / /| |/ / /_/ / /  / / /_/ / / /
/_/  |_/_/_/  /_/ |___/\__,_/_/  /_/\__/_/ /_/

        Wireless Auditing Toolkit
        Coded by: mkdirlove
"""

MENU = """
[1] WPS Attack
[2] WPA / WPA2 Attack
[3] Offline Bruteforce
[4] Install & Update
[5] Exit
"""


def clear_screen() -> None:
    os.system("clear")


def require_root() -> None:
    if os.geteuid() != 0:
        sys.exit("\033[1;91m\n[!] You must run this program as root.\n\033[0m")


def prompt(text: str) -> str:
    try:
        return input(text).strip()
    except EOFError:
        return ""


def show_menu() -> None:
    clear_screen()
    print("\033[93m" + BANNER + "\033[0m")
    print("\033[92m" + MENU + "\033[0m")


def set_monitor_mode(interface: str) -> None:
    os.system(f"ifconfig {interface} down && iwconfig {interface} mode monitor && ifconfig {interface} up")


def wps_attack() -> None:
    os.system("airmon-ng")
    interface = prompt("Enter your interface: ")
    if not interface:
        return
    set_monitor_mode(interface)
    print("\033[1mCtrl + C to stop.\033[0m")
    os.system(f"wash -i {interface}")
    print()
    bssid = prompt("BSSID: ")
    if not bssid:
        return
    print("\033[1mStarting WPS attack...\033[0m")
    sleep(5)
    os.system(f"reaver -i {interface} -b {bssid}")


def wpa_attack() -> None:
    os.system("airmon-ng")
    interface = prompt("Enter your interface: ")
    if not interface:
        return
    set_monitor_mode(interface)
    print("\033[1mCtrl + C to stop.\033[0m")
    sleep(3)
    os.system(f"airodump-ng {interface}")
    print()
    bssid = prompt("BSSID: ")
    channel = prompt("Channel: ")
    output_file = prompt("File name: ")
    if not all([bssid, channel, output_file]):
        return
    os.system(f"airodump-ng -c {channel} --bssid {bssid} -w {output_file} {interface}")


def offline_bruteforce() -> None:
    wordlist = prompt("Wordlist path: ")
    capture_file = prompt("Captured file path: ")
    if not wordlist or not capture_file:
        return
    os.system(f"aircrack-ng {capture_file} -w {wordlist}")


def install_update() -> None:
    clear_screen()
    print("This tool is available for Unix/Linux-like systems.")
    os.system("git clone https://github.com/mkdirlove/WI-TOOLKIT.git")
    os.system("cd WI-TOOLKIT && sudo bash ./update.sh")


def main() -> None:
    require_root()
    actions = {
        "1": wps_attack,
        "2": wpa_attack,
        "3": offline_bruteforce,
        "4": install_update,
        "5": lambda: sys.exit(0),
    }

    while True:
        show_menu()
        try:
            choice = prompt("\033[91mAirWraith> \033[0m")
        except KeyboardInterrupt:
            print()
            continue

        action = actions.get(choice)
        if action is None:
            continue

        try:
            action()
        except KeyboardInterrupt:
            print("\n[!] Interrupted.")

        if choice in {"1", "2", "3", "4"}:
            prompt("\nPress Enter to return to menu...")


if __name__ == "__main__":
    main()
