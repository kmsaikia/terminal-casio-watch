import sys
import time
from datetime import datetime, timezone, timedelta

def run_watch():
    # Hide cursor
    sys.stdout.write("\033[?25l")
    
    # IST Offset
    ist_offset = timezone(timedelta(hours=5, minutes=30))

    try:
        while True:
            # Get Time
            ist_now = datetime.now(timezone.utc).astimezone(ist_offset)

            day = ist_now.strftime("%a").upper()
            date = ist_now.strftime("%d")
            
            # Using 24h format for that classic Casio look, or %I for 12h
            time_val = ist_now.strftime("%I:%M:%S %p") 
            
            # Construct the Casio string
            # Layout: [ DAY DATE ] [ HH:MM:SS ]
            watch_face = f"[{day} {date}]  {time_val}"

            # \r moves cursor to start of line, \033[K clears any old trailing characters
            sys.stdout.write(f"\r{watch_face}\033[K")
            sys.stdout.flush()

            time.sleep(1)

    except KeyboardInterrupt:
        sys.stdout.write("\033[?25h") # Show cursor
        print("\n[POWER OFF]")

if __name__ == "__main__":
    run_watch()
