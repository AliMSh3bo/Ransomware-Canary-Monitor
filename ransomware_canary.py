import os
import sys
import time
from datetime import datetime
from watchdog.observers import Observer
from watchdog.events import FileSystemEventHandler


if os.name == 'nt':
    os.system('color')


BLUE = "\033[94m"
GREEN = "\033[92m"
YELLOW = "\033[93m"
RED = "\033[91m"
BOLD = "\033[1m"
ENDC = "\033[0m"

WATCH_DIR = "./Canary_Directory"

def print_banner():

    banner = r"""{RED}{BOLD}
  ____                                                      
 |  _ \  __ _ _ __  ___  ___  _ __ _____      ____ _ _ __ ___ 
 | |_) / _` | '_ \/ __|/ _ \| '_ ` _ \ \ /\ / / _` | '__/ _ \
 |  _ < (_| | | | \__ \ (_) | | | | | \ V  V / (_| | | |  __/
 |_| \_\__,_|_| |_|___/\___/|_| |_| |_|\_/\_/ \__,_|_|  \___|
             [ Ransomware Canary File Monitor v1.0 ]
{ENDC}""".replace("{RED}{BOLD}", RED + BOLD).replace("{ENDC}", ENDC)
    print(banner)


def setup_canary_environment():
    if not os.path.exists(WATCH_DIR):
        os.makedirs(WATCH_DIR)
        print(f"{BLUE}[*] Created Canary Directory: {WATCH_DIR}{ENDC}")
    

    canary_files = ["financial_report.docx", "passwords_backup.txt", "payroll_2026.xlsx"]
    for file_name in canary_files:
        file_path = os.path.join(WATCH_DIR, file_name)
        if not os.path.exists(file_path):
            with open(file_path, "w", encoding="utf-8") as f:
                f.write("CRITICAL_SECURITY_DATA_DO_NOT_ALTER_OR_ENCRYPT_SYSTEM_HONEYPOT")
            print(f"{GREEN}[+] Generated Canary File: {file_name}{ENDC}")


class RansomwareCanaryHandler(FileSystemEventHandler):
    def on_modified(self, event):
        if not event.is_directory:
            print(f"\n{RED}{BOLD}[🚨 CRITICAL ALERT] FILE MODIFICATION DETECTED!{ENDC}")
            print(f"{YELLOW}[!] Target Canary File:{ENDC} {event.src_path}")
            print(f"{YELLOW}[!] Timestamp:{ENDC} {datetime.now().isoformat()}")
            print(f"{RED}[🛡️ Incident Response] Triggering defensive quarantine procedures...{ENDC}")

    def on_deleted(self, event):
        if not event.is_directory:
            print(f"\n{RED}{BOLD}[🚨 CRITICAL ALERT] CANARY FILE DELETED/REMOVED!{ENDC}")
            print(f"{YELLOW}[!] Target Canary File:{ENDC} {event.src_path}")
            print(f"{RED}[🛡️ Incident Response] Potential Ransomware activity! Isolation protocol initiated.{ENDC}")

if __name__ == "__main__":
    print_banner()
    setup_canary_environment()
    
    event_handler = RansomwareCanaryHandler()
    observer = Observer()
    observer.schedule(event_handler, path=WATCH_DIR, recursive=False)
    
    print(f"\n{GREEN}[*] Stateful monitoring active on '{WATCH_DIR}'... Press Ctrl+C to stop.{ENDC}")
    observer.start()
    
    try:
        while True:
            time.sleep(1)
    except KeyboardInterrupt:
        print(f"\n{BLUE}[*] Stopping Monitor Service. Security Lab Offline.{ENDC}")
        observer.stop()
    observer.join()