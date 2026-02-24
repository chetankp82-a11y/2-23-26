medical = input("Enter a medical cause (Y/N): ").strip().upper()
if medical == "Y":
    print("You are allowed ")
else:
    atten = int(input("Enter your attendance percentage: "))
    if atten >= 75:
        print("You are allowed ")
    else:
        print("You are not allowed")