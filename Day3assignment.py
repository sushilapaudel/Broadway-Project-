age = int(input ("enter your age"))
has_license = input("Do you already have a license? (yes/no): ").lower()
country = input("Which country do you live in? ").lower()
if country != "nepal":
    print("This code is for Nepal only.")
if age >= 18 and has_license == "no":
    print("You are eligible to apply for a license in Nepal.")
elif age < 18:
    print("You are not eligible: you must be at least 18 years old.")
elif has_license == "yes":
    print("You already have a license.")