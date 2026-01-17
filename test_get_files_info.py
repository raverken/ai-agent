from functions.get_files_info import get_files_info

def print_result(title, result):
    print(title)
    if result:
        for line in result.split('\n'):
            print(f'  {line}')
    print()

def main():
    res1 = get_files_info("calculator", ".")
    print_result("Result for current directory:", res1)

    res2 = get_files_info("calculator", "pkg")
    print_result("Result for 'pkg' directory:", res2)

    res3 = get_files_info("calculator", "/bin")
    print_result("Result for '/bin' directory:", res3)

    res4 = get_files_info("calculator", "../")
    print_result("Result for '../' directory:", res4)

if __name__ == "__main__":
    main()
