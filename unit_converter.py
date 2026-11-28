while True:

    print("\n🔸 Simple Unit Converter 🔸")
    print("1. Length 📏")
    print("2. Weight ⚖️")
    print("3. Temperature 🌡️")
    print("q. Quit")

    op = input("Choose a conversion type: ")

    if op.lower() == 'q':
        break

    match op:
        case '1':
            print("1. m to cm\n2. cm to m")
        case '2':
            print("1. kg to g\n2. g to kg")
        case '3':
            print("1. C to F\n2. F to C")
        case _:
            print("Invalid option!")
            continue

    second_op = input("Choose conversion: ")

    if second_op.lower() == 'q':
        break

    if second_op not in ['1', '2']:
        print("Invalid conversion option!")
        continue

    value = input("Enter the value to convert: ")

    if value.lower() == 'q':
        break

    try:
        value = float(value)

        match op:

            case '1':
                if second_op == '1':
                    result = value * 100
                    unit = "cm"
                else:
                    result = value / 100
                    unit = "m"

            case '2':
                if second_op == '1':
                    result = value * 1000
                    unit = "g"
                else:
                    result = value / 1000
                    unit = "kg"

            case '3':
                if second_op == '1':
                    result = (value * 9/5) + 32
                    unit = "F"
                else:
                    result = (value - 32) * 5/9
                    unit = "C"

        print(f"Result: {result:.2f} {unit}")

    except ValueError:
        print("Error! Please enter a valid number!")

print("Bye! 👋")