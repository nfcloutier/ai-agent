from functions.get_file_content import get_file_content

TESTS = [
    ("calculator", "main.py"),
    ("calculator", "pkg/calculator.py"),
    ("calculator", "/bin/cat"),
    ("calculator", "pkg/does_not_exist.py")
]

for test in TESTS:
    print(get_file_content(test[0], test[1]) + "\n")