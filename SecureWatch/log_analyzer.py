def read_logs():
    with open("log_data") as file:
        data = file.read()
    return data

def analyze_logs(data):

    failedLogins = 0
    successfulLogins = 0
    totalLogins = 0

    failedIP = {}
    failedByUser = {}
    userIP = {}
    failedBeforeSuccess = {}
    successfulAfterFailures = {}
    failedByMinute = {}
    usersByMinute = {}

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
            key2 = (IP,user)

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

            if key2 not in failedBeforeSuccess:
                failedBeforeSuccess[key2] = 0
            failedBeforeSuccess[key2] += 1

            if key not in failedByMinute:
                failedByMinute[key] = 0
            failedByMinute[key] += 1

            if key not in usersByMinute:
                usersByMinute[key]= set()
            usersByMinute[key].add(user)
            
        if "SUCCESS" in line:
            successfulLogins += 1

            parts = line.split()
            user = parts[3]
            IP = parts[4]
            key2 = (IP,user)

            if key2 in failedBeforeSuccess:
                if failedBeforeSuccess[key2] >= 3:
                    successfulAfterFailures[key2] = failedBeforeSuccess[key2]

                failedBeforeSuccess[key2] = 0
            
        totalLogins += 1

    return { 
            "failedLogins": failedLogins,
            "successfulLogins": successfulLogins,
            "totalLogins": totalLogins,
            "failedIP": failedIP,
            "failedByUser": failedByUser,
            "userIP": userIP,
            "failedBeforeSuccess": failedBeforeSuccess,
            "successfulAfterFailures": successfulAfterFailures,
            "failedByMinute": failedByMinute,
            "usersByMinute": usersByMinute}
