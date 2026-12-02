def integer_validator(message, minimum=None, maximum=None):
    while True:
        try:
            number = int(input(message))

            if minimum is not None and number < minimum:
                print("Too low, try again.")
            elif maximum is not None and number > maximum:
                print("Too high, try again.")
            else:
                return number

        except ValueError:
            print("Need a whole number here.")


def float_validator(message):
    while True:
        try:
            number = float(input(message))

            if number < 0:
                print("Amount can't be negative.")
            else:
                return number

        except ValueError:
            print("Enter a valid number.")


def string_validator(message):
    while True:
        value = input(message).strip()

        if value == "":
            print("Can't leave this blank.")
        else:
            return value


def read_marks():
    while True:
        try:
            marks = list(map(float, input(
                "Enter marks separated by spaces: "
            ).split()))

            if len(marks) == 0:
                print("Nothing entered—type at least one mark.")
            else:
                valid = True

                for mark in marks:
                    if mark < 0 or mark > 100:
                        valid = False

                if valid:
                    return marks
                else:
                    print("Each mark must be from 0 to 100.")

        except ValueError:
            print("Numbers only, please.")