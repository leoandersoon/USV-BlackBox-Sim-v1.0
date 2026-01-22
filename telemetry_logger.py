import time

def get_sys_info():
    return count * 5 # this data can be anything

count = 0
start_time = time.time() # we just set the starting time to calculate how many seconds past

print(f"--- log started: {time.ctime()} ---")


with open("UART_log.txt", "a") as file: # we opened the file out of the while loop to protect our sources

    while time.time() - start_time < 10: # this line means that if the time we spent is longer than 10 seconds, run that block

        speed = get_sys_info() # updating sys info data every single time we repeat that block
        elapsed_time = round(time.time() - start_time, 2)
        pkg = f"*IDA,{count},{speed},{elapsed_time}#" 

        log_entry = f"{time.ctime()} | UART TX: {pkg}"
        print(log_entry)

        file.write(log_entry + "\n")

        count += 1

        time.sleep(1)

print(f"--- log finished: {time.ctime()} ---")