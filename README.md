# GoodMan Auditor - System Security Auditor

**GoodMan Auditor** is a lightweight, command-line security auditing and system check tool built for Linux environments (such as Kali Linux, Ubuntu, Debian, and Termux).

---

##  Features

-  **Network Audit:** Scans active network connections and identifies open listening ports.
-  **Permission Auditor:** Checks key system files (`/etc/shadow`, `/etc/passwd`, `/etc/sudoers`) for misconfigured or insecure file permissions.
-  **Resource Monitoring:** Displays current real-time CPU and RAM utilization metrics.
-  **CLI Visuals:** Features a clean, color-coded terminal banner and status indicators.

---

##  Installation & Usage

Follow these steps to set up and run **GoodMan Auditor** on your Linux machine or Termux:

### 1. Clone the repository
```bash
git clone https://github.com/GoodManRuto/cypher7.i0014N3.git
cd cypher7.i0014N3
```

### 2. Install dependencies
```bash
pip install -r requirements.txt
```

### 3. Run the audit
```bash
python3 goodman_audit.py
```

Run it with `sudo` to see all network connections.

## License
MIT License. Free to use, modify and distribute responsibly.
