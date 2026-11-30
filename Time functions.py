#demonstrate time functions
import time

today = time.time()
print("Today is ", today, "seconds since the beginning of the epoch.")
#ctime converts into readable format
todayDate = time.ctime()
print("Today is ", todayDate)

