#Q 5-->WAP which accepts marks and displays grades.
#Conditions:
# ≥ 75 → Distinction
# ≥ 60 → First Class
# ≥ 50 → Second Class
# < 50 → Fail

def check_grade(marks):
    if marks >= 75:
        print("Distiction")
    elif marks >= 60:
        print("First class")
    elif marks >= 50:
        print("second class")
    else:
        print("Fail")

def main():
    marks = int(input("Enter your marks: "))

    check_grade(marks)

if __name__ == "__main__":
    main()