import re

log_file = "sample_auth_small.log"
unique_ips = set()
total_lines = 0

ip_pattern = re.compile(r"\d+\.\d+\.\d+\.\d+")

with open(log_file, "r") as f:
    for line in f:
        total_lines += 1
        ips = ip_pattern.findall(line)
        unique_ips.update(ips)

print(f"Total lines read: {total_lines}")
print(f"Number of unique IPs: {len(unique_ips)}")
print("First 10 unique IPs (sorted):")
for ip in sorted(unique_ips)[:10]:
    print(ip)
