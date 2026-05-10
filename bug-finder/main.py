print("Bug Finder Tool")

code = input("Enter a line of code: ")

if "==" in code:
    print("No bug found (comparison operator detected)")
elif "=" in code and "==" not in code:
    print("Possible bug: assignment instead of comparison")
else:
    print("No obvious issue found")