# ============================================
# File    : 20_Job_Log_Report.py
# Purpose : Print a job log report. Practice variable scope (local, global)
#           and lambda with sorted, filter, and map.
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


# Function printInfo (**kwargs for print)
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
    failed_count = 0
    big_count = 0
    for job in job_logs:
        name = job['job']
        status = job['status']
        rows = job['rows']
        seconds = job['seconds']
        if status == 'FAILED':
            addAlert()
            failed_count = nextCount(failed_count)
        if isBigLoad(rows):
            big_count += 1
            result = 'BIG'
        else:
            result = 'SMALL'
        print(f"{name} | {status} | rows {rows} | {calculateSpeed(rows, seconds):.1f} rows/sec | {result}")

    printTitle("TOP 3 JOBS BY ROWS", "-")
    # Part E : Top Jobs (sorted + lambda)
    sorted_jobs = sorted(job_logs, key=lambda item: item["rows"], reverse=True)
    top_3_jobs = sorted_jobs[:3]
    for item in top_3_jobs:
        name = item['job']
        rows = item['rows']
        print(f"{name} | rows {rows}")

    printTitle("FAILED JOBS", "-")
    # Part F : Failed Jobs และ Big Success Jobs (filter + lambda)
    failed_jobs = list(filter(lambda x : x['status'] == "FAILED", job_logs))
    if len(failed_jobs) == 0:
        print("No failed jobs")
    for item in failed_jobs:
        name = job['job']
        print(name)

    printTitle("BIG SUCCESS JOBS", "-")
    big_success_jobs = list(filter(lambda y : y['status'] == "SUCCESS" and isBigLoad(y['rows']), job_logs))
    if len(big_success_jobs) == 0:
        print("No big success jobs")
    for item in big_success_jobs:
        name = job['job']
        print(name)

    printTitle("SHORT NAMES", "-")
    # Part G : Short Names (map + lambda)
    short_names = list(map(lambda item : item["job"].replace("load_", "") , job_logs))
    print(short_names)

    print("------------------------------")
    # Part H-1 : [SCOPE] (ค่า global speed, alert_count, failed_count)
    print(f"[SCOPE] global speed after calculateSpeed : {speed}")
    print(f"[SCOPE] alert_count (global keyword)      : {alert_count}")
    print(f"[SCOPE] failed_count (return value)       : {failed_count}")
    # Part H-2 : Control check
    if alert_count == failed_count and failed_count == len(failed_jobs):
        control_check = "PASS"
    else:
        control_check = "FAIL"
    # Part H-3 : Print SUMMARY
    printInfo("SUMMARY", total_jobs=len(job_logs), failed_jobs=len(failed_jobs),
              big_jobs=big_count, alert_count=alert_count,
              failed_count=failed_count, control_check=control_check)