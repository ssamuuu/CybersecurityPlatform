import ipaddress
from datetime import datetime, timedelta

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
    bruteForceIPs = set()
    failedTimesByIP = {}

    lines = data.split("\n")

    for line in lines:
        if not line.strip():
            continue

        parts = line.split()
        if len(parts)!=5: continue
        if parts[2] not in ("FAILED", "SUCCESS"): continue

        try:
            ipaddress.ip_address(parts[4])
        except ValueError:
            continue

        if parts[2] == "FAILED":
          
            failedLogins += 1
            date = parts[0]
            time = parts[1]
            minute = time[:5]
            user = parts[3]
            IP = parts[4]
            key = (IP, minute, date)
            key2 = (IP,user)

            dateAndTime = datetime.strptime(date + " " + time, "%Y-%m-%d %H:%M:%S")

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

            if IP not in failedTimesByIP:
                failedTimesByIP[IP]= []
            failedTimesByIP[IP].append(dateAndTime)

            for IP, times in failedTimesByIP.items():

                for i in range(len(times)):
                    count = 0
                    for j in range(i, len(times)):
                        difference = times[j] - times[i]

                        if difference <= timedelta(minutes=5):
                            count +=1
                        else:
                            break

                    if count >=5:
                        bruteForceIPs.add(IP)
                        break

            if key not in usersByMinute:
                usersByMinute[key]= set()
            usersByMinute[key].add(user)
            
        elif parts[2] == "SUCCESS":

            successfulLogins += 1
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
            "usersByMinute": usersByMinute,
            "bruteForceIPs": bruteForceIPs}