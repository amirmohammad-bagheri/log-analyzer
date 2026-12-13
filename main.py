failed_counts = {}

with open("sample.log") as file:
    for line in file:
        parts = line.strip().split()
        date, time, user, ip, status = parts

        if status == "FAILED":
            failed_counts[ip] = failed_counts.get(ip, 0) + 1

print(failed_counts)