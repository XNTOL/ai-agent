from functions.write_file import write_file

a = write_file("calculator", "lorem.txt", "wait, this isn't lorem ipsum")
print("Result of exisiting lorem.txt")
print(a)
print("")

b = write_file("calculator", "pkg/morelorem.txt", "lorem ipsum dolor sit amet")
print("Result of new morelorem.txt")
print(b)
print("")

c = write_file("calculator", "/tmp/temp.txt", "this should not be allowed")
print("Result of not allowed file writing")
print(c)
