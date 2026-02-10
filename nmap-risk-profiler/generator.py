def save_target(target):
    with open("reports/report.txt", "w") as f:
        f.write(target)
    print("[+] Report saved in reports/report.txt")
