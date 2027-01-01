import math
print("========== RosterIQ ==========")
print()
print("REGISTER PLAYER")
print()

player_name = input("Enter your name: ").strip()
while not player_name:
    print("Error: Player name cannot be empty.")
    player_name = input("Enter your name: ").strip()

while True:
    try:
        age = int(input("Enter age: "))
    except ValueError:
        print("Error: Enter a whole number.")
        continue

    if age > 0:
        break
    print("Error: Age must be greater than zero.")

primary_role = input("Enter primary role: ").strip()
while not primary_role:
    print("Error: Primary role cannot be empty.")
    primary_role = input("Enter primary role: ").strip()

batting_style = input("Enter batting style: ").strip()
while not batting_style:
    print("Error: Batting style cannot be empty.")
    batting_style = input("Enter batting style: ").strip()

bowling_style = input("Enter bowling style: ").strip()
while not bowling_style:
    print("Error: Bowling style cannot be empty.")
    bowling_style = input("Enter bowling style: ").strip()

while True:
    try:
        matches_played = int(input("Enter matches played: "))
    except ValueError:
        print("Error: Enter a whole number.")
        continue

    if matches_played >=0:
        break
    print("Error: Matches played must be at least zero.")

while True:
    try:
        runs_scored = int(input("Enter runs scored: "))
    except ValueError:
        print("Error: Enter a whole number.")
        continue

    if runs_scored >= 0:
        break
    print("Error: runs scored must be at least zero.")

while True:
    try:
        batting_average = float(input("Enter batting average: "))
    except ValueError:
        print("Error: Enter a valid batting average.")
        continue

    if math.isfinite(batting_average) and batting_average >= 0:
        break
    print("Error: Batting average must be a finite, non-negative number.")

availability_input = input("Available? (yes/no): ").strip().lower()
while availability_input not in ("yes", "y", "no", "n"):
    print("Error: Enter yes or no")
    availability_input = input("Available? (yes/no:): ").strip().lower()
availability = availability_input in ("yes", "y")

print()
print("========== RosterIQ ==========")
print()
print("PLAYER PROFILE")
print()
print(f"Name: {player_name}")
print(f"Age: {age}")
print(f"Primary Role: {primary_role}")
print(f"Batting Style: {batting_style}")
print(f"Bowling Style: {bowling_style}")
print()
print("PLAYER STATISTICS")
print()
print(f"Matches Played: {matches_played}")
print(f"Runs Scored: {runs_scored}")
print(f"Batting Average: {batting_average:.2f}")

if batting_average >= 40 and matches_played >= 20:
    print("Performance: Established Performer")
elif batting_average >= 30 and matches_played >= 10:
    print("Performance: Consistent Performer")
else:
    print("Performance: Developing Performer")

print()
print("AVAILABILITY")
print()
print(f"Availability: {availability}")
print()
print("==============================")
