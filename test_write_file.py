from functions.write_files import write_file

def print_result(title, result):
    print(title)
    print(f'  {result}')

def main():
    res1 = write_file("calculator", "lorem.txt", "wait, this isn't lorem ipsum")
    print_result('Writing to "new_file.txt":', res1)

    res2 = write_file("calculator", "pkg/morelorem.txt", "lorem ipsum dolor sit amet")
    print_result('Writing to "pkg/new_file_in_pkg.txt":', res2)

    res3 = write_file("calculator", "/tmp/temp.txt", "this should not be allowed")
    print_result('Writing to "../outside_file.txt":', res3)


if __name__ == "__main__":
    main()







