import math

def problem1():
    print("\n--- Problem 1: Continuous Compound Interest ---")

    P0 = float(input("Enter the initial investment amount: "))
    t = float(input("Enter the number of years: "))
    r = float(input("Enter the annual interest rate (decimal form): "))

    Pt = P0 * math.exp(r * t)

    print("Final amount:", Pt)


def problem2():
    print("\n--- Problem 2: Savings Account Balance After 24 Months ---")

    d = float(input("Enter the monthly deposit amount: "))
    r = float(input("Enter the annual interest rate (decimal form): "))

    k = 12

    P24 = d * (((1 + r / k) ** 24 - 1) / (r / k))

    print("Final balance after 24 months:", P24)


def problem3():
    print("\n--- Problem 3: Required Monthly Deposit ---")

    P24 = float(input("Enter the desired down payment amount: "))
    r = float(input("Enter the annual interest rate (decimal form): "))

    k = 12

    d = P24 / (((1 + r / k) ** 24 - 1) / (r / k))

    print("Required monthly deposit:", d)


def problem4():
    print("\n--- Problem 4: Mortgage Payment Calculator ---")

    P0 = float(input("Enter amount to borrow: "))
    r = float(input("Enter annual interest rate (decimal form): "))
    N = float(input("Enter loan term in years: "))

    k = 12

    d = P0 / ((1 - (1 + r / k) ** (-N * k)) / (r / k))

    print("Monthly payment:", d)


def problem5():
    print("\n--- Problem 5: Affordable House Price Calculator ---")

    d = float(input("Enter the monthly payment you can afford: "))
    r = float(input("Enter annual interest rate (decimal form): "))

    k = 12

    # 15-year mortgage
    N = 15
    P15 = d * ((1 - (1 + r / k) ** (-N * k)) / (r / k))

    # 30-year mortgage
    N = 30
    P30 = d * ((1 - (1 + r / k) ** (-N * k)) / (r / k))

    print("Maximum loan amount for a 15-year mortgage:", P15)
    print("Maximum loan amount for a 30-year mortgage:", P30)


while True:
    print("\nSupplemental Chapter 3")
    print("1. Continuous Compound Interest")
    print("2. Savings Account Balance After 24 Months")
    print("3. Required Monthly Deposit")
    print("4. Mortgage Payment Calculator")
    print("5. Affordable House Price Calculator")
    print("6. Exit")

    choice = input("\nSelect a problem (1-6): ")

    if choice == "1":
        problem1()
    elif choice == "2":
        problem2()
    elif choice == "3":
        problem3()
    elif choice == "4":
        problem4()
    elif choice == "5":
        problem5()
    elif choice == "6":
        print("Goodbye!")
        break
    else:
        print("Invalid choice. Please try again.")
