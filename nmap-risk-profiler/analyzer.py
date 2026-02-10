import subprocess

def scan_target(target):
    print("[+] Scanning target:", target)

    result = subprocess.run(
        ["nmap", "-F", target],
        capture_output=True,
        text=True
    )
    return result.stdout

