from functions.run_python_file import run_python_file

a = run_python_file("calculator", "main.py") #(should print the calculator's usage instructions)
print("Result of main.py")
print(a)
print("")

b = run_python_file("calculator", "main.py", ["3 + 5"]) #(should run the calculator... which gives a kinda nasty rendered result)
print("Result of main.py, [3+5]")
print(b)
print("")

c = run_python_file("calculator", "tests.py") #(should run the calculator's tests successfully)
print("Result of tests.py")
print(c)
print("")

d = run_python_file("calculator", "../main.py") #(this should return an error)
print("Result of ../main.py")
print(d)
print("")

e = run_python_file("calculator", "nonexistent.py") #(this should return an error)
print("Result of nonexistent.py")
print(e)
print("")

f = run_python_file("calculator", "lorem.txt") #(this should return an error)
print("Result of lorem.txt")
print(f)
print("")
