batches = [19,21,22,23,24]
departments = ["ece","cse","cse-e","ai&ds","civil","eee","mech"]
sections = ["a","b","c"]
print("batches:", batches)
print("department:", departments)
print("sections:", sections)

roll_numbers = {}

while True:
    batch = input("enter your batch(series):")
    department = input("enter your department:")
    section = input("enter your section:")

    if batch in map(str, batches):  # converting batches to string for match
        if department in departments:
            if section in sections:
                key = (batch, department, section)
                if key not in roll_numbers:
                    roll_numbers[key] = 1
                else:
                    roll_numbers[key] += 1
                roll_number = f"{batch}-{department}-{section}-{roll_numbers[key]:03d}"
                print("your roll number is:", roll_number)
            else:
                print("invalid section")
        else:
            print("invalid department")
    else:
        print("invalid batch")

    repeat = input("do u want to continue assigning roll_numbers(yes/no):")
    if repeat.lower() == "no":
        break
