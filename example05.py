total_seconds = int(input("Enter video duration in seconds : "))
minutes = total_seconds // 60
seconds = total_seconds % 60
print(f"Duration : {minutes} minutes and {seconds} seconds")