def normal_probability():
    total_students = 120
    mechanical = 40

    print("\n--- Normal Probability (Step-by-Step) ---")

    print("\nFormula:")
    print("P(A) = Favorable Outcomes / Total Outcomes")

    print("\nGiven:")
    print(f"Total Students = {total_students}")
    print(f"Mechanical Students = {mechanical}")

    not_mechanical = total_students - mechanical
    print(f"\nStep 1: Not Mechanical = {total_students} - {mechanical} = {not_mechanical}")

    P_not_mech = not_mechanical / total_students
    print(f"Step 2: P(Not Mechanical) = {not_mechanical} / {total_students}")

    print(f"\nFinal Answer = {round(P_not_mech, 3)}")


def joint_probability():
    P_graduate = 0.65
    P_python_given_graduate = 0.55

    print("\n--- Joint Probability (Step-by-Step) ---")

    print("\nFormula:")
    print("P(A ∩ B) = P(A) × P(B | A)")

    print("\nGiven:")
    print(f"P(Graduate) = {P_graduate}")
    print(f"P(Python | Graduate) = {P_python_given_graduate}")

    print("\nStep 1: Substitute values")
    print(f"P = {P_graduate} × {P_python_given_graduate}")

    P_joint = P_graduate * P_python_given_graduate

    print(f"Step 2: Multiply")
    print(f"P = {round(P_joint, 4)}")


def conditional_probability():
    P_transport = 0.40
    P_car_and_transport = 0.25

    print("\n--- Conditional Probability (Step-by-Step) ---")

    print("\nFormula:")
    print("P(A | B) = P(A ∩ B) / P(B)")

    print("\nGiven:")
    print(f"P(Transport) = {P_transport}")
    print(f"P(Car AND Transport) = {P_car_and_transport}")

    print("\nStep 1: Substitute values")
    print(f"P = {P_car_and_transport} / {P_transport}")

    P_car_given_transport = P_car_and_transport / P_transport

    print(f"Step 2: Divide")
    print(f"P = {round(P_car_given_transport, 3)}")


def bayes_theorem():
    P_A = 0.5
    P_B = 0.3
    P_C = 0.2

    P_D_given_A = 0.02
    P_D_given_B = 0.03
    P_D_given_C = 0.05

    print("\n--- Bayes Theorem (Step-by-Step) ---")

    print("\nFormula:")
    print("P(C | D) = [P(D | C) × P(C)] / P(D)")

    print("\nGiven:")
    print(f"P(A)={P_A}, P(B)={P_B}, P(C)={P_C}")
    print(f"P(D|A)={P_D_given_A}, P(D|B)={P_D_given_B}, P(D|C)={P_D_given_C}")

    print("\nStep 1: Calculate Total Probability P(D)")
    print("P(D) = (0.02×0.5) + (0.03×0.3) + (0.05×0.2)")

    P_D = (P_D_given_A * P_A) + \
          (P_D_given_B * P_B) + \
          (P_D_given_C * P_C)

    print(f"P(D) = {round(P_D, 4)}")

    print("\nStep 2: Apply Bayes Formula")
    numerator = P_D_given_C * P_C
    print(f"Numerator = 0.05 × 0.2 = {numerator}")

    P_C_given_D = numerator / P_D
    print(f"P(C|D) = {numerator} / {round(P_D,4)}")

    print(f"\nFinal Answer = {round(P_C_given_D, 3)}")


def marginal_probability():
    P_IT = 0.5
    P_HR = 0.3
    P_Finance = 0.2

    P_laptop_given_IT = 0.8
    P_laptop_given_HR = 0.5
    P_laptop_given_Finance = 0.4

    print("\n--- Marginal Probability (Step-by-Step) ---")

    print("\nFormula:")
    print("P(Laptop) = Σ [P(Department) × P(Laptop | Department)]")

    print("\nGiven:")
    print("IT=0.5, HR=0.3, Finance=0.2")
    print("Laptop usage: 0.8, 0.5, 0.4")

    print("\nStep 1: Substitute values")
    print("(0.5×0.8) + (0.3×0.5) + (0.2×0.4)")

    term1 = P_IT * P_laptop_given_IT
    term2 = P_HR * P_laptop_given_HR
    term3 = P_Finance * P_laptop_given_Finance

    print(f"Step 2: Calculate each term")
    print(f"= {term1} + {term2} + {term3}")

    P_laptop = term1 + term2 + term3

    print(f"\nFinal Answer P(Laptop) = {round(P_laptop, 3)}")


# MENU
while True:
    print("\n========== PROBABILITY MENU ==========")
    print("1. Normal Probability")
    print("2. Joint Probability")
    print("3. Conditional Probability")
    print("4. Bayes Theorem")
    print("5. Marginal Probability")
    print("6. Exit")

    try:
        choice = int(input("Enter your choice: "))

        if choice == 1:
            normal_probability()
        elif choice == 2:
            joint_probability()
        elif choice == 3:
            conditional_probability()
        elif choice == 4:
            bayes_theorem()
        elif choice == 5:
            marginal_probability()
        elif choice == 6:
            print("Exiting program...")
            break
        else:
            print("Invalid choice!")

    except ValueError:
        print("Please enter a valid number!")