from functions.run_python_file import run_python_file


result = run_python_file("calculator", "main.py")
print("1\n")
print(result)

result = run_python_file("calculator", "main.py", ["3 + 5"])
print("2\n")
print(result)

result = run_python_file("calculator", "tests.py")
print("3\n")
print(result)

result = run_python_file("calculator", "../main.py")
print("4\n")
print(result)

result = run_python_file("calculator", "nonexistent.py")
print("5\n")
print(result)

result = run_python_file("calculator", "lorem.txt")
print("6\n")
print(result)