def log_analyzer(filename):
    counts = {}
    try:                                    # ← try now starts BEFORE open()
        with open(filename, "r") as file:   # ← now this line IS protected
            for line in file:
                parts=line.split()
                if len(parts) >= 4:
                    event_type = parts[2]
                    if event_type == "LOGIN_FAILED":
                        user_name=parts[3].split("=")[1]
                        counts[user_name] = counts.get(user_name, 0) + 1
            flagged_users = {}
            for user_name, count in counts.items():
                if count>=2:
                    flagged_users[user_name]=count
        
        with open("write.txt" ,"w") as file:
            for user_name, count in counts.items():
                file.write(f"User: {user_name} | Failed Attempts: {count}\n")          

        
            return flagged_users
        
    except FileNotFoundError:
        return "File not found"


print(log_analyzer("access.log"))

