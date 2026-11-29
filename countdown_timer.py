import time

print("===== COUNTDOWN TIMER =====")

seconds = int(input("Enter countdown time in seconds: "))

if seconds <= 0:
    print("Please enter a positive number!")

else:
    while seconds > 0:
        print(seconds)
        time.sleep(1)
        seconds -= 1

    print("Time's up!")