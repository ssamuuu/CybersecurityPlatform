with open("demo.txt") as file:
    data = file.read()

failedLogins = 0
successfulLogins = 0
totalLogins = 0
failedIP = {}

lines = data.split("\n")

for line in lines:
    if not line.strip():
        continue

    if "FAILED" in line:
        failedLogins += 1

        parts = line.split()
        IP = parts[4]

    if IP in failedIP:
        failedIP[IP]+=1

    else:
        failedIP[IP]=1
        
    if "SUCCESS" in line:
        successfulLogins += 1
    totalLogins += 1


print(failedLogins,"failed logins detected")
print(successfulLogins,"successful logins detected")
print(totalLogins,"total logins detected")

for ip, attempts in failedIP.items():
    if attempts >= 3: 
        print(ip, "-", attempts, "failed attempts")




