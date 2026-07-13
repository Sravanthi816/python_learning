# ------------------------------------------------------------
# Log Analyzer
# ------------------------------------------------------------
# This program reads an access log file and:
# 1. Counts failed login attempts for each user.
# 2. Identifies users with multiple failed login attempts.
# 3. Writes the failed login summary to an output file.
# ------------------------------------------------------------

def log_analyzer(filename):
    # Dictionary to store the number of failed login attempts
    counts = {}

    try:
        # Open the log file for reading
        with open(filename, "r") as file:
            for line in file:
                parts = line.split()

                # Ensure the line has the expected format
                if len(parts) >= 4:
                    event_type = parts[2]

                    # Process only failed login events
                    if event_type == "LOGIN_FAILED":
                        user_name = parts[3].split("=")[1]

                        # Increase failed login count
                        counts[user_name] = counts.get(user_name, 0) + 1

        # Store users with two or more failed login attempts
        flagged_users = {}

        for user_name, count in counts.items():
            if count >= 2:
                flagged_users[user_name] = count

        # Write the summary to a text file
        with open("write.txt", "w") as file:
            for user_name, count in counts.items():
                file.write(
                    f"User: {user_name} | Failed Attempts: {count}\n"
                )

        return flagged_users

    except FileNotFoundError:
        return "File not found"


print(log_analyzer("access.log"))


# ------------------------------------------------------------
# Get Distinct Users
# ------------------------------------------------------------
# This program reads an access log file and counts
# how many times each user appears in the log.
# ------------------------------------------------------------

def get_distinct_users(filename):
    # Dictionary to store username and occurrence count
    distinct_user = {}

    # Open the log file
    with open(filename, "r") as file:
        for line in file:
            parts = line.split()

            # Validate the log format
            if len(parts) >= 4:

                # Extract username from "user=<username>"
                user = parts[3].split("=")

                if len(user) == 2:
                    username = user[1]

                    # Increment count if user already exists
                    if username in distinct_user:
                        distinct_user[username] += 1
                    else:
                        # Add user to dictionary with initial count
                        distinct_user[username] = 1

    # Return dictionary items as a list of tuples
    return list(distinct_user.items())


print(get_distinct_users("access.log"))


