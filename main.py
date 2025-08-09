fees = int(input("Enter your school fees: "))
subjects = int(input("Enter your number of subjects: "))

if fees < 100000:
    print("This student cannot take the exam.")
elif subjects < 12:
    print("This student cannot take the exam.")
else:
    print("This student can take the exam.")
     
    
