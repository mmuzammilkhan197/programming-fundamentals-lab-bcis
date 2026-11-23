name = input("Enter your name: ")
age = int(input("Enter age: "))
gender = input("Enter gender (M/F): ").upper()
weight = float(input("Enter weight (kg): "))
height = float(input("Enter height (cm): "))

if age <= 0 or weight <= 0 or height <= 0:
    print("Invalid input")
elif gender != "M" and gender != "F":
    print("Invalid gender")
else:
    height_m = height / 100
    bmi = weight / (height_m ** 2)

    if bmi < 18.5:
        category = "Underweight"
    elif bmi < 25:
        category = "Normal"
    elif bmi < 30:
        category = "Overweight"
    else:
        category = "Obese"

    if gender == "M":
        calories = (10 * weight + 6.25 * height - 5 * age + 5) * 1.55
    else:
        calories = (10 * weight + 6.25 * height - 5 * age - 161) * 1.55

    protein = weight * 1.6

    print("\n======= HEALTH REPORT =======")
    print(f"Name            : {name}")
    print(f"BMI             : {bmi:.2f} ({category})")
    print(f"Daily Calories  : {calories:.2f}")
    print(f"Protein         : {protein:.2f} g")
    print("=============================")
    print("Note: this is only an estimate.")