"""This Python program monitors a text file to detect changes in its content. Every 5 seconds, 
it reads the file and compares the current content with the previous one 
to identify lines that have been modified, added, or deleted. 
When it detects a change, it displays it on the screen and records it in a file named log.txt, 
saving the line number, the previous content, the new content, and the date and time of the change. 
This allows you to keep a record of all modifications made to the file."""
import os
import time
from datetime import datetime

file = input("Enter the name of the file to be saved(only txt files): ")

if os.path.exists(file):
    with open(file, "r", encoding="utf-8") as my_file:
        last_content = my_file.read().split("\n")
else:
    last_content = []

def change():
    """
    Checks whether the monitored file has changed from the previously saved content.
    It reads the current contents of the file and compares them line
    by line with the previous version.

    It detects modified, added, or deleted lines. Each change is displayed on
    the screen and recorded in “log.txt” along with the line number, the
    previous content, the new content, and the date and time of the change
    (line_number;old_text;new_text;date;time).

    Finally, it updates the saved content for the next check.

    Output:
    """
    global last_content

    if not os.path.exists(file):
        raise FileNotFoundError("File not found")

    with open(file, "r", encoding="utf-8") as my_file:
        actual_content = my_file.read().split("\n")

    now = datetime.now()
    date = now.strftime("%d-%m-%Y")
    time_now = now.strftime("%H:%M:%S")

    for i in range(min(len(actual_content), len(last_content))):
        if actual_content[i] != last_content[i]:
            print("Line modified:", i + 1, ";last line: ", last_content[i].strip(), ",new line: ", actual_content[i].strip())

            log_line = f"{i+1};{last_content[i].strip()};{actual_content[i].strip()};{date};{time_now}\n"

            with open("log.txt", "a", encoding="utf-8") as log:
                log.write(log_line)

    if len(actual_content) > len(last_content):
        for i in range(len(last_content), len(actual_content)):
            print("New line:", i + 1, actual_content[i].strip())

            log_line = f"{i+1};;{actual_content[i].strip()};{date};{time_now}\n"

            with open("log.txt", "a", encoding="utf-8") as log:
                log.write(log_line)

    elif len(last_content) > len(actual_content):
        for i in range(len(actual_content), len(last_content)):
            print("Deleted line:", i + 1, last_content[i].strip())

            log_line = f"{i+1};{last_content[i].strip()};;{date};{time_now}\n"

            with open("log.txt", "a", encoding="utf-8") as log:
                log.write(log_line)

    last_content = actual_content.copy()

while True:
    try:
        change()
    except Exception as e:
        print("Error: ", e)

    time.sleep(5)
