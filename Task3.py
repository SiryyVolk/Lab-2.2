import re
import time
from collections import defaultdict

def top_n(counts, n=5):                                     # Function to get top n items from counts dictionary
    return sorted(counts.items(), key=lambda kv: kv[1], reverse=True)[:n] 
                                                            # Sorts dictionary by value and returns top n items

start = time.time()                                         # Start timer

counts = defaultdict(int)                                   # Create a dictionary to keep track of IPs
ip_pattern = re.compile(r"\d+\.\d+\.\d+\.\d+")

def ip_parse(line):
    # Extract IP address using regex
    match = re.search(ip_pattern, line)     
    return match.group(0) if match else None                # Return the matched IP or None if no match

with open("sample_auth_small.log", "r") as f:
        for line in f:
            if "Failed password" in line:
                parts = line.split()
                ip = parts[-4]                              # IP usually appears 4th from end
                counts[ip] += 1
end = time.time()

top_attackers = top_n(counts, 5)

print("Top 5 attacker IPs:")
for i, (ip, count) in enumerate(top_attackers, start=1):    # Enumerate through top attackers
                                                
    print(f"{i}. {ip} -- {count}")                          # Prints ip address and count

# Write full dictionary to file
with open("failed_counts.txt", "w") as out:                 # Create and open file for writing
    out.write("ip,failed_count\n")                          # Write header line
    for ip, count in counts.items():                        # Iterate through dictionary
        out.write(f"{ip},{count}\n")                        # Write ip,count to file

print("\nWrote failed_counts.txt")                          # Notify user of file write
print(f"Elapsed: {end - start:.2f} seconds")                # Print elapsed time