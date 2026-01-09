import schedule
import time
import os
import json
from datetime import datetime
from dotenv import load_dotenv
from checker import check_availability
from notification import send_notification
from constants import get_zizum_id, get_theme_id, get_branch_name, get_theme_name

# Load environment variables
load_dotenv(dotenv_path=".env") 

def job():
    target_date = os.environ.get("TARGET_DATE")
    
    # Resolve IDs using constants
    raw_theme = os.environ.get("THEME_NUM")
    raw_branch = os.environ.get("ZIZUM_NUM")
    
    theme_num = get_theme_id(raw_theme)
    zizum_num = get_zizum_id(raw_branch)
    
    # Get friendly names for logging
    theme_name = get_theme_name(theme_num)
    branch_name = get_branch_name(zizum_num)

    if not all([target_date, theme_num, zizum_num]):
        print("Error: Missing configuration in .env")
        return

    print(f"[{datetime.now()}] Checking for empty seats on {target_date} (Theme: {theme_name}, Branch: {branch_name})...")
    
    # Check availability
    available_slots = check_availability(target_date, theme_num, zizum_num)
    
    if available_slots:
        message = f"📢 *Empty Seats Found!* \nDate: {target_date}\n"
        for slot in available_slots:
            message += f"- {slot}\n"
        
        message += f"\n<https://keyescape.com/web/home.php|Book Now>"
        
        send_notification(message)
        print("Notification sent!")
    else:
        print("No seats found.")

def main():
    # Schedule the job every 30 seconds
    schedule.every(30).seconds.do(job)
    
    print("Bot started...")
    
    # Show current config with resolved names
    t_date = os.environ.get('TARGET_DATE')
    t_theme = get_theme_name(get_theme_id(os.environ.get('THEME_NUM')))
    t_branch = get_branch_name(get_zizum_id(os.environ.get('ZIZUM_NUM')))
    
    print(f"Target: Date={t_date}, Theme={t_theme}, Branch={t_branch}")
    print("Press Ctrl+C to exit.")
    
    # Run once immediately
    job()
    
    while True:
        schedule.run_pending()
        time.sleep(1)

if __name__ == "__main__":
    main()
