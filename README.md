# Real-Time Ransomware Canary File Monitor (Honeypot Endpoint Security)

An advanced, reactive endpoint security solution designed to detect and alert on unauthorized file system modifications and early-stage ransomware encryption behavior using localized canary directory deployments.

---

## 🛡️ Problem It Solves
Modern ransomware strains encrypt operational files at blistering speeds, making detection through traditional signature-based antiviruses difficult once execution begins. This script acts as a **Deception-based Honeypot (Canary Files)**. By placing highly attractive, fake enterprise documents inside critical file systems and monitoring them continuously, any encryption loop touching these directories triggers defensive quarantine alerts instantly before the ransomware reaches actual production assets.

---

## ⚙️ How It Works
1. **Automated Environment Provisioning:** Programmatically deploys a dedicated security sector (`Canary_Directory`) and seeds it with high-value targets (`financial_report.docx`, `passwords_backup.txt`).
2. **Stateful Event Interception:** Employs asynchronous multi-threaded kernel hooks via the `watchdog` framework to monitor target I/O system operations.
3. **Behavioral Heuristic Triaging:** Dynamically monitors file structures for unexpected modification and quick deletion sequences—the structural calling card of mass ransomware operations.
4. **Instant Incident Escalation:** Immediately outputs high-visibility `CRITICAL` indicators with timestamps for Security Operations Center (SOC) analysts to quickly isolate the affected host.

---

## 🚀 Usage & Implementation

### Prerequisites
Install the required asynchronous kernel-monitoring framework:
```bash
pip install watchdog
Execution
Run the live active honeypot deployment using the following execution path:

Bash
python ransomware_canary.py
📊 Sample CLI Output
Plaintext
  ____                                                      
 |  _ \  __ _ _ __  ___  ___  _ __ _____      ____ _ _ __ ___ 
 | |_) / _` | '_ \/ __|/ _ \| '_ ` _ \ \ /\ / / _` | '__/ _ \
 |  _ < (_| | | | \__ \ (_) | | | | | \ V  V / (_| | | |  __/
 |_| \_\__,_|_| |_|___/\___/|_| |_| |_|\_/\_/ \__,_|_|  \___|
             [ Ransomware Canary File Monitor v1.0 ]

[*] Created Canary Directory: ./Canary_Directory
[+] Generated Canary File: financial_report.docx
[+] Generated Canary File: passwords_backup.txt
[+] Generated Canary File: payroll_2026.xlsx

[*] Stateful monitoring active on './Canary_Directory'... Press Ctrl+C to stop.

[🚨 CRITICAL ALERT] FILE MODIFICATION DETECTED!
[!] Target Canary File: ./Canary_Directory\financial_report.docx
[!] Timestamp: 2026-06-23T19:21:09.190100
[🛡️ Incident Response] Triggering defensive quarantine procedures...

[🚨 CRITICAL ALERT] CANARY FILE DELETED/REMOVED!
[!] Target Canary File: ./Canary_Directory\financial_report.docx
[🛡️ Incident Response] Potential Ransomware activity! Isolation protocol initiated.
🧠 What I Learned
Deception Technology Architecture: Applied defensive engineering frameworks by utilizing honeypots to identify malicious processes before they spread.

Kernel Event Interception: Implemented real-time system file auditing layers using Python event listeners to capture low-level file modifications.

Incident Response Pipeline: Designed defensive, programmatic remediation workflows mimicking automated playbook routing for Tier-1 threat mitigation.