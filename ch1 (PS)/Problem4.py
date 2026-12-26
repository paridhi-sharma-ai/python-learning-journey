# Ques= Write a program to print the contents of a directory using the os module. Search online for the function which does that.
import os

# os.environ is a dictionary-CH1 (PS)
env_vars = dict(os.environ)

# Printing the content
for key, value in env_vars.items():
    print(f"{key}: {value}")