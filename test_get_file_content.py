from functions.get_file_content import get_file_content

def print_result(title, content):
    print(title)
    if isinstance(content, str):
        if len(content) > 1500:
            print(content[:1500] + '...')
            if 'truncated at' in content:
                print('  [truncation message present]')
        else:
            print(content)
    print()

def main():
    print_result('lorem.txt:', get_file_content('calculator', 'lorem.txt'))
    print_result('main.py:', get_file_content('calculator', 'main.py'))
    print_result('pkg/calculator.py:', get_file_content('calculator', 'pkg/calculator.py'))
    print_result('/bin/cat:', get_file_content('calculator', '/bin/cat'))
    print_result('pkg/does_not_exist.py:', get_file_content('calculator', 'pkg/does_not_exist.py'))

if __name__ == "__main__":
    main()
