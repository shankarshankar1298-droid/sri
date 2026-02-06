import datetime

# Get current date and time
now = datetime.datetime.now()

# Extract date
year = now.year
month = now.month
day = now.day

# Extract time
hour = now.hour
minute = now.minute
second = now.second

# Display output
print("Current Date and Time")
print("---------------------")
print("Date :", day, "-", month, "-", year)
print("Time :", hour, ":", minute, ":", second)

# End of program
