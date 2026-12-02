# ============================================
# File    : 20_Job_Log_Report.py
# Purpose : The scheduler writes a log for each job. The team needs a report of speed,
#           top jobs, failed jobs, and alerts.
# Concepts: Using  `lambda` With `sorted()`, `filter()` and `map()`
#           understand Variable Scope: local, global, Read value global and `global` keyword
# Issue   : #44
# Author  : Watacharapon
# Date    : 2026-11-30
# ============================================

# Main data
BIG_LOAD_ROWS = 300      # constant (global)
speed = 0                # global variable
alert_count = 0          # global counter

job_logs = [
    {"job": "load_orders", "status": "SUCCESS", "rows": 1000, "seconds": 12.5},
    {"job": "load_customers", "status": "FAILED", "rows": 0, "seconds": 3.2},
    {"job": "load_returns", "status": "SUCCESS", "rows": 200, "seconds": 5.0},
    {"job": "load_payments", "status": "SUCCESS", "rows": 800, "seconds": 20.4},
    {"job": "load_products", "status": "FAILED", "rows": 500, "seconds": 4.0},
    {"job": "load_stock", "status": "SUCCESS", "rows": 350, "seconds": 7.7},
]


# Part A : Copy 2 function from file 18
# Function Print a title with lines **additional
def printTitle(title, symbol="="):
    print(symbol*30)
    print(title)
    print(symbol*30)


# Part D printInfo (**kwargs for print)
def printInfo(title, symbol="-", **info):
    print(symbol*30)
    print(title)
    print(symbol*30)
    for key, value in info.items():
        label = key.replace("_", " ")
        print(f"{label:<16} : {value}")
    print(symbol*30)


# Part B : Function Is Big Load (function read global)
def isBigLoad(rows):
    if rows >= BIG_LOAD_ROWS:
        return True
    else:
        return False

# Part C : Function Calculate Speed (variable local Name duplicates with global)
def calculateSpeed(rows, seconds):
    speed = 0
    if seconds > 0:
        speed = rows / seconds
        return speed
    else:
        return speed

# Part D : Function Alert Counter (global keyword เทียบกับ return)
# Method A (Use global)
def addAlert():
    global alert_count
    alert_count += 1

# Method B (Use return)
def nextCount(current):
    current += 1
    return current

# Part E : Top Jobs (sorted + lambda)
variable_sorted = sorted(job_logs, key=lambda item: item["rows"], reverse=True)
top_3_jobs = variable_sorted[:3]
for item in top_3_jobs:
    job = item['job']
    rows = item['rows']
    print(f"{job} | rows {rows}")

# Part F : Failed Jobs และ Big Success Jobs (filter + lambda)
failed_jobs = list(filter(lambda x : x['status'] == "FAILED", job_logs))
print(failed_jobs)
variable_filter = list(filter(lambda y : y['status'] == "SUCCESS" and isBigLoad(rows), job_logs))
print(variable_filter)

# Part G : Short Names (map + lambda)
variable_map = list(map(lambda item : item["job"].replace("load_", "") , job_logs))
print(variable_map)
