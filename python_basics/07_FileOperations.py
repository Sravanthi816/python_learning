# --------------------------------------------
# File Handling Practice
# Topics:
# - Writing files
# - Reading files
# - Counting words
# - Counting lines
# - Extracting matching lines
# - Simple log analysis
# --------------------------------------------


# Create a sample text file
with open("sample.txt", "w") as file:
    file.write("Python is powerful\n")
    file.write("Python is easy to learn\n")
    file.write("Automation saves time\n")


# --------------------------------------------
# Count the number of words in a file
# --------------------------------------------
def word_counter(filename):
    try:
        with open(filename, "r") as file:
            content = file.read()

        # Split text into words
        words = content.split()

        return len(words)

    except FileNotFoundError:
        return "File doesn't exist"


print(word_counter("sample.txt"))


# --------------------------------------------
# Count the number of lines in a file
# --------------------------------------------
def count_lines(filename):
    try:
        with open(filename, "r") as file:
            content = file.readlines()

        return len(content)

    except FileNotFoundError:
        return "File doesn't exist"


print(count_lines("sample.txt"))


# --------------------------------------------
# Extract all lines containing a keyword
# and write them into another file
# --------------------------------------------
def extract_line_with_word(input_file, output_file, keyword):

    with open(input_file, "r") as file:
        content = file.readlines()

    with open(output_file, "w") as file:
        for line in content:
            if keyword in line:
                file.write(line)

    return f"Lines containing '{keyword}' were written to {output_file}"


print(
    extract_line_with_word(
        "sample.txt",
        "python_lines.txt",
        "Python"
    )
)


# Display extracted lines
with open("python_lines.txt", "r") as file:
    print(file.read())


# --------------------------------------------
# Create a sample application log
# --------------------------------------------
with open("app.log", "w") as file:
    file.write("INFO: server started\n")
    file.write("ERROR: connection failed\n")
    file.write("INFO: retrying\n")
    file.write("ERROR: timeout\n")
    file.write("INFO: connected\n")


# --------------------------------------------
# Count INFO and ERROR log messages
# --------------------------------------------
def analyze_log(filename):

    counts = {
        "INFO": 0,
        "ERROR": 0
    }

    with open(filename, "r") as file:
        for line in file:

            if "INFO" in line:
                counts["INFO"] += 1

            elif "ERROR" in line:
                counts["ERROR"] += 1

    return counts


print(analyze_log("app.log"))