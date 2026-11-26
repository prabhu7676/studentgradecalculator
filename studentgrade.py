def grade(avg):
    if avg >= 80:
        return "A"
    elif 65 <= avg < 80:
        return "B"
    elif 50 <= avg < 65:
        return "C"
    elif 40 <= avg < 50:
        return "D"
    else:
        return "F"


def is_pass(marks):
    return all(mark >= 40 for mark in marks)


def main():
    print("STUDENT GRADE CALCULATOR")

    name = input("Student name: ")

    marks = []
    for i in range(1, 4):
        mark = float(input(f"Subject {i} marks: "))
        marks.append(mark)

    total = sum(marks)
    avg = total / len(marks)

    print("Name:", name)
    print("Average:", round(avg, 2))
    print("Grade:", grade(avg))
    print("Pass:", is_pass(marks))


if __name__ == "__main__":
    main()