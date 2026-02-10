from analyzer import scan_target
from generator import save_target

target = input("Enter target IP or Domain: ")

save_target(target)
output = scan_target(target)

print("\n- - - Scan Result - - -")
print(output)
