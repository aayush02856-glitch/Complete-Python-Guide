# Convert a duration of 5,000 seconds into hours, minutes and remaining seconds.

SECONDS = 5000   # SECONDS is a constant 

hours   = SECONDS // 3600
minutes = (SECONDS % 3600) // 60
seconds = (SECONDS % 3600) % 60

print("Hours   : ",hours)
print("Minutes : ",minutes)
print("Seconds : ",seconds)