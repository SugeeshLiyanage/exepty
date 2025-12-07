try:
    age_input = input("Enter your age: ")
    age = int(age_input)
    if age < 0 or age > 115:
        raise ValueError("there is no way your that old")
    if age % 2 == 0:
        print("your is even.")
    else:
        print(" your age is odd.")

except ValueError as e:
    print("ValueError:", e)