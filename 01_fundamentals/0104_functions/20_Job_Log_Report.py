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

# Part H : Main loop and Control check
if len(job_logs) == 0:
    print("No job logs to check")
else:
    printTitle("JOB LOG REPORT")
    for job in job_logs:
        job_1 = job['job']
        status = job['status']
        rows = job['rows']
        seconds = job['seconds']
        print(f"{job_1} | {status} | row {rows} {calculateSpeed(rows, seconds)} rows/sec")

    printTitle("TOP 3 JOBS BY ROWS", "-")
    # Part E : Top Jobs (sorted + lambda)
    variable_sorted = sorted(job_logs, key=lambda item: item["rows"], reverse=True)
    top_3_jobs = variable_sorted[:3]
    for item in top_3_jobs:
        job = item['job']
        rows = item['rows']
        print(f"{job} | rows {rows}")

    printTitle("TOP 3 JOBS BY ROWS", "-")
    # Part F : Failed Jobs และ Big Success Jobs (filter + lambda)
    failed_jobs = list(filter(lambda x : x['status'] == "FAILED", job_logs))
    for job in failed_jobs:
        job_2 = job['job']
        print(job_2)

    printTitle("BIG SUCCESS JOBS", "-")
    variable_filter = list(filter(lambda y : y['status'] == "SUCCESS" and isBigLoad(rows), job_logs))
    for job in variable_filter:
        job_3 = job['job']
        print(job_3)

    printTitle("SHORT NAMES", "-")
    # Part G : Short Names (map + lambda)
    variable_map = list(map(lambda item : item["job"].replace("load_", "") , job_logs))
    print(variable_map)

    print("------------------------------")
    # Part H-1 : [SCOPE] (ค่า global speed, alert_count, failed_count)
    print(f"[SCOPE] global speed after calculateSpeed : {speed}")
    print(f"[SCOPE] alert_count (global keyword)      : {alert_count}")
    print(f"[SCOPE] failed_count (return value)       : 2")
    # Part H-2 : Control check

    # Part H-3 : Print SUMMARY
    printInfo("SUMMARY", "-",total_jobs=len(job_logs), failed_jobs=len(failed_jobs), alert_count=alert_count)