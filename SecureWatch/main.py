with open("demo.txt") as file:
    data = file.read()

failedLogins = 0
successfulLogins = 0
totalLogins = 0

failedIP = {}
failedByUser = {}
userIP = {}
failedBeforeSuccess = {}
successfulAfterFailures = {}
failedByMinute = {}
usersByMinute={}

lines = data.split("\n")

for line in lines:
    if not line.strip():
        continue

    if "FAILED" in line:
        failedLogins += 1

        parts = line.split()
        date = parts[0]
        time = parts[1]
        minute = time[:5]
        user = parts[3]
        IP = parts[4]
        key = (IP, minute, date)

        if IP in failedIP:
            failedIP[IP]+=1
        else:
            failedIP[IP]=1

        if user in failedByUser:
            failedByUser[user]+=1
        else:
            failedByUser[user]=1

        if IP not in userIP:
            userIP[IP] = set()
        userIP[IP].add(user)

        if IP not in failedBeforeSuccess:
            failedBeforeSuccess[IP] = 0
        failedBeforeSuccess[IP] += 1

        if key not in failedByMinute:
            failedByMinute[key] = 0
        failedByMinute[key] += 1

        if key not in usersByMinute:
            usersByMinute[key]= set()
        usersByMinute[key].add(user)
        
    if "SUCCESS" in line:
        successfulLogins += 1

        parts = line.split()
        IP = parts[4]
    
        if IP in failedBeforeSuccess:
            if failedBeforeSuccess[IP] >= 3:
                successfulAfterFailures[IP] = failedBeforeSuccess[IP]
        
    totalLogins += 1

print(failedLogins,"failed logins detected")
print(successfulLogins,"successful logins detected")
print(totalLogins,"total logins detected")

for ip, attempts in failedIP.items():
    if attempts >= 3: 
        print("Suspicious actions:",ip, "-", attempts, "failed attempts")


for user, attempts in failedByUser.items():
    if attempts >= 3: 
        print("Suspicious user:", user, "-", attempts, "failed attempts")

for ip, users in userIP.items():
    print("IP address user analysis:", ip, "-", len(users), "different users", "named", users )

for ip, count in successfulAfterFailures.items():
    print("POSSIBLE ACCOUNT COMPROMISE:", ip, "-", count, "failed attempts followed by successful login")

for key, count in failedByMinute.items():
    ip, minute, date = key
    if count >= 3:
        print("BRUTE FORCE DETECTED:",ip, count, "failed attempts at", minute, "at date", "-", date)

for key, users in usersByMinute.items():
    ip, minute, date = key

    if len(users)>= 4:
        print("PASSWORD SPRAYING DETECTED:", ip, "-", len(users), "different usernames targeted during",minute)