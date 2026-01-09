import schedule
import time
import threading
import collections
from datetime import datetime
from checker import check_availability
from notification import send_notification
from constants import get_theme_name, get_branch_name

class SchedulerService:
    def __init__(self):
        self.is_running = False
        self.thread = None
        self.targets = [] # List of {'date': 'YYYY-MM-DD', 'theme': 'ID', 'branch': 'ID'}
        self.time_range = {'start': '00:00', 'end': '23:59'} 
        self.logs = collections.deque(maxlen=50) # Keep last 50 logs
        self.lock = threading.Lock()

    def log(self, message):
        timestamp = datetime.now().strftime("%H:%M:%S")
        entry = f"[{timestamp}] {message}"
        print(entry) # Print to console as well
        with self.lock:
            self.logs.append(entry)

    def get_logs(self):
        with self.lock:
            return list(self.logs)

    def update_settings(self, new_targets, new_time_range):
        """
        new_targets: list of dicts
        new_time_range: dict {'start': 'HH:MM', 'end': 'HH:MM'}
        """
        with self.lock:
            self.targets = new_targets
            if new_time_range:
                self.time_range = new_time_range
        self.log(f"Config updated: {len(new_targets)} targets, Range: {self.time_range['start']}~{self.time_range['end']}")

    def job(self):
        with self.lock:
            current_targets = list(self.targets)
            current_range = dict(self.time_range)
        
        if not current_targets:
            self.log("No targets configured. Waiting...")
            return

        for target in current_targets:
            if not self.is_running: break
            
            try:
                t_date = target['date']
                t_theme = target['theme']
                t_branch = target['branch']
                
                friendly_branch = get_branch_name(t_branch)
                friendly_theme = get_theme_name(t_theme)
                
                self.log(f"Checking {t_date} | {friendly_branch} - {friendly_theme}...")
                
                # check_availability returns list of strings "HH:MM (Theme: ...)"
                available_slots = check_availability(t_date, t_theme, t_branch)
                
                if available_slots:
                    # Filter based on time range
                    filtered_slots = []
                    for slot in available_slots:
                        if self.is_in_range(slot, current_range):
                            filtered_slots.append(slot)
                    
                    if filtered_slots:
                        msg = f"📢 *Empty Seats Found!* \nDate: {t_date}\nBranch: {friendly_branch}\nTheme: {friendly_theme}\n"
                        for slot in filtered_slots:
                            msg += f"- {slot}\n"
                        msg += f"\n<https://keyescape.com/web/home.php|Book Now>"
                        
                        send_notification(msg)
                        self.log(f"FOUND SEATS! Notification sent for {friendly_theme}")
                    elif available_slots:
                        self.log(f"Seats found for {friendly_theme} but outside time range.")
            
            except Exception as e:
                self.log(f"Error checking target: {e}")
            
            time.sleep(1.1) # Increased interval to avoid blocking

    def is_in_range(self, slot_str, time_range):
        """
        slot_str: "10:20 (Theme: Name)"
        time_range: {'start': '09:00', 'end': '22:00'}
        """
        try:
            # Extract time from slot string (first 5 chars "HH:MM")
            slot_time_str = slot_str[:5]
            slot_time = datetime.strptime(slot_time_str, "%H:%M").time()
            
            start_time = datetime.strptime(time_range['start'], "%H:%M").time()
            end_time = datetime.strptime(time_range['end'], "%H:%M").time()
            
            return start_time <= slot_time <= end_time
        except ValueError:
            print(f"Error parsing time validation: slot={slot_str}")
            return False

    def _run(self):
        # Clear existing jobs
        schedule.clear()
        # Register job - checking every 30 seconds for the entire batch
        # Note: If batch is large, 30s might be too frequent. 
        # For now, we run the 'job' function which iterates ALL targets once.
        schedule.every(30).seconds.do(self.job)
        
        # Run once immediately
        try:
            self.job()
        except Exception as e:
            self.log(f"Error in initial job run: {e}")
        
        while self.is_running:
            try:
                schedule.run_pending()
            except Exception as e:
                self.log(f"Scheduler loop error: {e}")
            time.sleep(1)

    def start(self):
        if self.is_running:
            self.log("Scheduler is already running.")
            return
        
        self.is_running = True
        self.thread = threading.Thread(target=self._run, daemon=True)
        self.thread.start()
        self.log("Scheduler started.")

    def stop(self):
        if not self.is_running:
            return
        
        self.is_running = False
        if self.thread:
            self.thread.join(timeout=2)
        self.log("Scheduler stopped.")

# Singleton instance
scheduler = SchedulerService()
