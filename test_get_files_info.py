from functions.get_files_info import get_files_info
TESTS = [
    ("calculator", "."),
    ("calculator", "pkg"),
    ("calculator", "/bin"),
    ("calculator", "../")
]
for test in TESTS:
    result = get_files_info(test[0], test[1])
    if not result is None:
        print(result)
