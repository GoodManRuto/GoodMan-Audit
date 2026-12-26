#!/usr/bin/env python3
import os
import sys
import psutil
from colorama import Fore, Style, init

init(autoreset=True)

BANNER = f"""
{Fore.GREEN}
  === GoodMan ===
  // SECURITY & AUDIT SYSTEM v1.0 //
{Style.RESET_ALL}"""

def check_root():
    if os.geteuid() != 0:
        print(f"{Fore.YELLOW}[!] Warning: Running without root privileges. Some system checks may be restricted.{Style.RESET_ALL}")

def audit_system():
    print(f"\n{Fore.CYAN}[+] Starting System Audit & Security Checks...{Style.RESET_ALL}\n")

    # 1. Open Ports Check
    print(f"{Fore.BLUE}[1] Scanning Listening Network Services:{Style.RESET_ALL}")
    try:
        connections = psutil.net_connections(kind='inet')
    except (psutil.AccessDenied, PermissionError):
        connections = None
    listening = [conn for conn in connections or [] if conn.status == 'LISTEN']

    if connections is None:
        print(f"    {Fore.YELLOW}[!] Cannot list connections here. Try running with sudo.{Style.RESET_ALL}")
    elif listening:
        for conn in listening:
            print(f"    - Port {conn.laddr.port} is OPEN (PID: {conn.pid})")
    else:
        print(f"    {Fore.GREEN}[✓] No listening ports found.{Style.RESET_ALL}")

    # 2. Critical File Permissions
    print(f"\n{Fore.BLUE}[2] Checking Critical System File Permissions:{Style.RESET_ALL}")
    critical_files = ['/etc/passwd', '/etc/shadow', '/etc/sudoers']
    
    for filepath in critical_files:
        if os.path.exists(filepath):
            st = os.stat(filepath)
            permissions = oct(st.st_mode)[-3:]
            if st.st_mode & 0o022 or (filepath == '/etc/shadow' and st.st_mode & 0o007):
                print(f"    {Fore.RED}[×] WARNING: {filepath} permissions are insecure ({permissions}){Style.RESET_ALL}")
            else:
                print(f"    {Fore.GREEN}[✓] {filepath} permissions OK ({permissions}){Style.RESET_ALL}")

    # 3. System Memory and Resource Usage
    print(f"\n{Fore.BLUE}[3] System Resource Overview:{Style.RESET_ALL}")
    cpu = psutil.cpu_percent(interval=1)
    memory = psutil.virtual_memory().percent
    print(f"    - CPU Usage: {cpu}%")
    print(f"    - Memory Usage: {memory}%")

    print(f"\n{Fore.GREEN}[✔] Audit Completed Successfully.{Style.RESET_ALL}")

if __name__ == '__main__':
    print(BANNER)
    check_root()
    audit_system()
  
