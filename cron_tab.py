# Method 1: Using python-crontab library (Real Cron Jobs)
# pip install python-crontab

from crontab import CronTab
import os
import sys
from datetime import datetime
# from timeLogger import log_current_time

def setup_cron_job():
    """Setup actual cron job using python-crontab"""
    
    # Create a new cron tab
    cron = CronTab(user=True)  # Use current user's crontab
    
    # Get the current script path
    script_path = os.path.abspath(log_current_time)
    python_path = sys.executable
    
    # Create the cron job - runs every 30 seconds
    # Note: Cron minimum is 1 minute, so we'll use every minute
    job = cron.new(command=f'{python_path} {script_path} --log-only')
    job.setall('*/2 * * * *')  # Every minute (cron doesn't support seconds)
    
    # # For 30-second intervals, we need a different approach
    # # Let's create two jobs: one at minute 0, one at minute 30
    # job1 = cron.new(command=f'{python_path} {script_path} --log-only')
    # job1.setall('* * * * *')  # Every minute at second 0
    
    # job2 = cron.new(command=f'sleep 30 && {python_path} {script_path} --log-only')
    # job2.setall('* * * * *')  # Every minute at second 30
    
    # Write the cron jobs
    cron.write()
    
    print("Cron jobs created successfully!")
    print("Job 1: Runs every minute at second 0")
    print("Job 2: Runs every minute at second 30 (effectively every 30 seconds)")
    
    # List all cron jobs
    print("\nCurrent cron jobs:")
    for job in cron:
        print(f"  {job}")

def log_current_time():
    """Function to log current time"""
    current_time = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    log_message = f"[{current_time}] Cron job executed\n"
    
    # Create logs directory if it doesn't exist
    os.makedirs("logs", exist_ok=True)
    
    # Write to log file
    with open("logs/cron_time_log.txt", "a", encoding="utf-8") as file:
        file.write(log_message)
    
    print(f"Cron logged: {current_time}")

def remove_cron_jobs():
    """Remove all cron jobs created by this script"""
    cron = CronTab(user=True)
    script_path = os.path.abspath(__file__)
    
    # Remove jobs that match our script
    cron.remove_all(command=f'*{script_path}*')
    cron.write()
    
    print("Cron jobs removed successfully!")

if __name__ == "__main__":
    if '--setup-cron' in sys.argv:
        setup_cron_job()
    elif '--remove-cron' in sys.argv:
        print("removing cron")
    else:
        # Normal script execution
        print("Running main task...")

# # ============================================================================
# # Method 2: Using APScheduler with CronTrigger (True Cron Expressions)
# # pip install apscheduler

# from apscheduler.schedulers.blocking import BlockingScheduler
# from apscheduler.triggers.cron import CronTrigger
# from apscheduler.triggers.interval import IntervalTrigger
# import signal

# def setup_apscheduler_cron():
#     """Setup APScheduler with cron expressions"""
    
#     scheduler = BlockingScheduler()
    
#     # Method 1: Using interval for 30 seconds (more accurate)
#     scheduler.add_job(
#         func=log_current_time,
#         trigger=IntervalTrigger(seconds=30),
#         id='log_time_30sec',
#         name='Log Time Every 30 Seconds',
#         replace_existing=True
#     )
    
#     # Method 2: Using cron expression (every minute, but we can add logic for 30sec)
#     scheduler.add_job(
#         func=log_with_delay,
#         trigger=CronTrigger.from_crontab('* * * * *'),  # Every minute
#         id='log_time_cron',
#         name='Log Time with Cron Expression',
#         replace_existing=True
#     )
    
#     # Handle graceful shutdown
#     def signal_handler(signum, frame):
#         print("\nShutting down scheduler...")
#         scheduler.shutdown()
#         sys.exit(0)
    
#     signal.signal(signal.SIGINT, signal_handler)
#     signal.signal(signal.SIGTERM, signal_handler)
    
#     print("APScheduler started with cron jobs...")
#     print("Logging every 30 seconds to: logs/cron_time_log.txt")
#     print("Press Ctrl+C to stop")
    
#     try:
#         scheduler.start()
#     except KeyboardInterrupt:
#         print("\nScheduler stopped.")

# def log_with_delay():
#     """Log immediately and after 30 seconds"""
#     # Log immediately
#     log_current_time()
    
#     # Schedule another log after 30 seconds
#     import threading
#     timer = threading.Timer(30.0, log_current_time)
#     timer.start()

# # ============================================================================
# # Method 3: Using schedule library with cron-like syntax
# # pip install schedule

# import schedule

# def setup_schedule_cron():
#     """Setup schedule library with cron-like functionality"""
    
#     # Every 30 seconds
#     schedule.every(30).seconds.do(log_current_time)
    
#     # You can also use more cron-like expressions:
#     # schedule.every().minute.at(":00").do(log_current_time)  # Every minute at second 0
#     # schedule.every().minute.at(":30").do(log_current_time)  # Every minute at second 30
    
#     print("Schedule-based cron started...")
#     print("Logging every 30 seconds to: logs/cron_time_log.txt")
#     print("Press Ctrl+C to stop")
    
#     try:
#         while True:
#             schedule.run_pending()
#             time.sleep(1)
#     except KeyboardInterrupt:
#         print("\nScheduler stopped.")

# # ============================================================================
# # Main execution
# # ============================================================================

# if __name__ == "__main__":
#     import sys
    
#     if len(sys.argv) > 1 and sys.argv[1] == "--log-only":
#         # This is called by the actual cron job
#         log_current_time()
#     elif len(sys.argv) > 1 and sys.argv[1] == "--setup-cron":
#         # Setup real cron jobs (Linux/Mac/WSL only)
#         setup_cron_job()
#     elif len(sys.argv) > 1 and sys.argv[1] == "--remove-cron":
#         # Remove cron jobs
#         remove_cron_jobs()
#     elif len(sys.argv) > 1 and sys.argv[1] == "--apscheduler":
#         # Use APScheduler with cron expressions
#         setup_apscheduler_cron()
#     elif len(sys.argv) > 1 and sys.argv[1] == "--schedule":
#         # Use schedule library
#         setup_schedule_cron()
#     else:
#         print("Python Cron Job Time Logger")
#         print("=" * 30)
#         print("Choose an option:")
#         print("1. python script.py --setup-cron     # Setup real cron jobs (Linux/Mac/WSL)")
#         print("2. python script.py --remove-cron    # Remove cron jobs")
#         print("3. python script.py --apscheduler    # Use APScheduler (Recommended for Windows)")
#         print("4. python script.py --schedule       # Use schedule library")
#         print("5. python script.py --log-only       # Log once (used by cron)")
#         print()
#         print("For Windows, use option 3 (APScheduler) or setup Windows Task Scheduler")
#         print()
        
#         choice = input("Enter option number (3 recommended for Windows): ").strip()
        
#         if choice == "1":
#             setup_cron_job()
#         elif choice == "2":
#             remove_cron_jobs()
#         elif choice == "3":
#             setup_apscheduler_cron()
#         elif choice == "4":
#             setup_schedule_cron()
#         elif choice == "5":
#             log_current_time()
#         else:
#             print("Invalid choice. Running APScheduler by default...")
#             setup_apscheduler_cron()