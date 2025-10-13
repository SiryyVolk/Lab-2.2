from collections import defaultdict

counts = defaultdict(int)           # Create a dictionary to keep track of IPs
matches = 0

import re
pattern = r"\d+\.\d+\.\d+\.\d+"
def ip_parse(line):
    # Extract IP address using regex
    match = re.search(pattern, line)
    return match.group(0) if match else None
    

with open("sample_auth_small.log") as f:
    for line in f:
        if "Failed password" in line or "Invalid user" in line:
            # extract ip
            ip = ip_parse(line)
            if ip:
                counts[ip] += 1
print(counts)