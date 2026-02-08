import time
from datetime import datetime
import winsound

def set_alarm(alarm_time):
    print(f" Alarm set for {alarm_time}")
    while True:
        current_time = datetime.now().strftime("%H:%M:%S")
        print("Current Time:", current_time, end="\r")

        if current_time == alarm_time:
            print("\n Wake up! Alarm ringing!")
            for _ in range(5):
                winsound.Beep(1000, 1000)
            break

        time.sleep(1)

def main():
    alarm_time = input("Enter alarm time (HH:MM:SS): ")
    set_alarm(alarm_time)

if __name__ == "__main__":
    main()
