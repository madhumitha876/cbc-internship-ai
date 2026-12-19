# day-01/hello.py  - run from the repo folder:  python day-01/hello.py
import platform
from datetime import date

name = "Madhumitha"         
goal = "Complete day to day tasks on time"  

print(f"Hi, I am {name}. Today is {date.today():%d %b %Y}.")
print(f"My goal for this internship: {goal}.")
print("Python version:", platform.python_version())
