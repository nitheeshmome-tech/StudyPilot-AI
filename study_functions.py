def calculate_weekly_hrs(daily_hrs):
    return daily_hrs * 7

def calculate_monthly_hrs(weekly_hrs):
    return weekly_hrs * 30

name = input("Enter your name:")
daily_hrs = float(input("Enter the number of study hours"))
weekly_hrs = calculate_weekly_hrs(daily_hrs)
monthly_hrs = calculate_monthly_hrs(weekly_hrs)

print("\n Study report")

print("Student name:", name)
print("Daily Study hours:",daily_hrs)
print("Weekly Study hours:",weekly_hrs)
print("Monthly Study hours:",monthly_hrs)



















