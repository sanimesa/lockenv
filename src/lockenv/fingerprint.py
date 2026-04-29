import os
import platform
import subprocess
import hashlib
import base64

def get_machine_fingerprint():
    """
    Collects semi-immutable machine properties to generate a hardware-bound fingerprint.
    Works across Linux, Windows, and macOS.
    """
    def _get_id():
        try:
            if platform.system() == "Linux":
                for p in ["/etc/machine-id", "/var/lib/dbus/machine-id"]:
                    if os.path.exists(p):
                        with open(p, "r") as f: return f.read().strip()
            elif platform.system() == "Windows":
                # Get UUID via PowerShell
                cmd = "powershell (Get-CimInstance Win32_ComputerSystemProduct).UUID"
                return subprocess.check_output(cmd, shell=True).decode().strip()
            elif platform.system() == "Darwin":
                # Get UUID via ioreg
                cmd = "ioreg -rd1 -c IOPlatformExpertDevice | grep IOPlatformUUID"
                res = subprocess.check_output(cmd, shell=True).decode()
                return res.split('"')[-2]
        except Exception:
            pass
        return None

    components = [
        platform.node(),     # Hostname
        platform.system(),   # OS
        platform.machine(),  # Architecture
        _get_id()            # Hardware UUID
    ]
    
    # Filter out None and join
    raw_id = "|".join([str(c) for c in components if c])
    return hashlib.sha256(raw_id.encode()).hexdigest()

if __name__ == "__main__":
    print(f"Machine Fingerprint: {get_machine_fingerprint()}")
