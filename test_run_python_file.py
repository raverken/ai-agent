from functions.run_python_file import run_python_file

def print_result(title, result):
    print(title)
    print(result if result else '[No output]')
    print()

def main():
    print_result('main.py (no args):', run_python_file('calculator', 'main.py'))
    print_result('main.py (with args):', run_python_file('calculator', 'main.py', ['3 + 5']))
    print_result('tests.py:', run_python_file('calculator', 'tests.py'))
    print_result('../main.py:', run_python_file('calculator', '../main.py'))
    print_result('nonexistent.py:', run_python_file('calculator', 'nonexistent.py'))
    print_result('lorem.txt:', run_python_file('calculator', 'lorem.txt'))

if __name__ == "__main__":
    main()
