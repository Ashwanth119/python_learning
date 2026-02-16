# Simple Python script to log current time every 30 seconds
# Works on Windows (no actual cron needed)

import time
from datetime import datetime
import os

def log_current_time():
    """Log current time to file"""
    current_time = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    log_message = f"[{current_time}] Time logged\n"
    
    # Create logs directory if it doesn't exist
    os.makedirs("logs", exist_ok=True)
    
    # Write to log file
    with open("logs/time_log.txt", "a", encoding="utf-8") as file:
        file.write(log_message)
    
    print(f"Logged: {current_time}")

def main():
    """Main function to run the scheduler"""
    print("Starting time logger... (Press Ctrl+C to stop)")
    print("Logging to: logs/time_log.txt")
    
    try:
        while True:
            log_current_time()
            time.sleep(30)  # Wait 30 seconds
    except KeyboardInterrupt:
        print("\nTime logger stopped.")

# if __name__ == "__main__":
main()