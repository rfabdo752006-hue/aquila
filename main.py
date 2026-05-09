if choice == "1":
    print("\n--- Aquila Education ---")
    subject = input("Choose (1) Physics - Ohm's Law or (2) Chemistry - Moles: ")
    
    if subject == "1":
        # حساب قانون أوم اللي أنت كنت بتدرسه
        v = float(input("Enter Voltage (V): "))
        r = float(input("Enter Resistance (R): "))
        print("The Current (I) = " + str(v/r) + " Amperes")
    elif subject == "2":
        # حسابات كيميائية بسيطة
        mass = float(input("Enter Mass (g): "))
        molar_mass = float(input("Enter Molar Mass (g/mol): "))
        print("Number of Moles = " + str(mass/molar_mass) + " mol")