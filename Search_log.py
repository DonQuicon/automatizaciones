"""This program allows you to restore the contents of a text file to a specific point in time 
using a log file (log.txt) that contains the changes made previously.
The user enters a date and time, and the program compares that point in time with the file's current state.
"""
from datetime import datetime
import os

text_file = input("Enter the name of the file to be restaured(only txt files): ")
log_file = "log.txt"
new_file = "save.txt"
state_file = "state_file.txt"

date = input("Enter the date (DD-MM-YYYY): ")
time = input("Enter the time (HH:MM:SS): ")

user_datetime = datetime.strptime(f"{date} {time}", "%d-%m-%Y %H:%M:%S")

with open(text_file, "r", encoding="utf-8") as my_file:
    content_lines = my_file.readlines()

with open(new_file, "w", encoding="utf-8") as my_file:
    my_file.writelines(content_lines)

with open(log_file, "r", encoding="utf-8") as my_file:
    log_lines = my_file.readlines()

def restore_backward(content_lines, log_lines, user_datetime):
    """
    Docstring para restore_backward
    
    :param content_lines: Descripción
    :param log_lines: Descripción
    :param user_datetime: Descripción
    """
    for line in reversed(log_lines):
        parts = line.strip().split(";")
        if len(parts) < 5:
            continue

        line_num = int(parts[0])
        old_text = parts[1]
        new_text = parts[2]
        log_date = parts[3]
        log_time = parts[4]

        log_datetime = datetime.strptime(f"{log_date} {log_time}", "%d-%m-%Y %H:%M:%S")

        if log_datetime > user_datetime:
            idx = line_num - 1
            if 0 <= idx < len(content_lines):
                content_lines[idx] = old_text + "\n"
                print("Restore backward:", line.strip())

def restore_forward(content_lines, log_lines, user_datetime):
    """
    Docstring para restore_forward
    
    :param content_lines: Descripción
    :param log_lines: Descripción
    :param user_datetime: Descripción
    """
    for line in log_lines:
        parts = line.strip().split(";")
        if len(parts) < 5:
            continue

        line_num = int(parts[0])
        old_text = parts[1]
        new_text = parts[2]
        log_date = parts[3]
        log_time = parts[4]

        log_datetime = datetime.strptime(f"{log_date} {log_time}", "%d-%m-%Y %H:%M:%S")

        if log_datetime <= user_datetime:
            idx = line_num - 1
            if 0 <= idx < len(content_lines):
                content_lines[idx] = new_text + "\n"
                print("Restore forward:", line.strip())

if os.path.exists(state_file):
    with open(state_file, "r", encoding="utf-8") as f:
        current_status_str = f.read().strip()
        current_status_datetime = datetime.strptime(current_status_str, "%d-%m-%Y %H:%M:%S")
else:
    last_parts = log_lines[-1].strip().split(";")
    current_status_datetime = datetime.strptime(f"{last_parts[3]} {last_parts[4]}", "%d-%m-%Y %H:%M:%S")

if user_datetime < current_status_datetime:
    restore_backward(content_lines, log_lines, user_datetime)
elif user_datetime > current_status_datetime:
    restore_forward(content_lines, log_lines, user_datetime)
else:
    print("The file is already in that version.")

with open(text_file, "w", encoding="utf-8") as my_file:
    my_file.writelines(content_lines)

with open(state_file, "w", encoding="utf-8") as f:
    f.write(user_datetime.strftime("%d-%m-%Y %H:%M:%S"))
