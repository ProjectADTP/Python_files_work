def read_file(file_path):
    with open(file_path, 'r', encoding='UTF-8') as file:
        print(file.read())


def read_lines(file_path):
    with open(file_path, 'r', encoding='UTF-8') as file:
        for line in file:
            yield line


def print_lines(file_path):
    for line in read_lines(file_path):
        print(line.strip())


def add_new_lines(file_path):
    with open(file_path, 'a', encoding='UTF-8') as file:
        for i in range(10):
            file.write(f"\nНовая строка {i + 1}")


def copy_file_binary(source_path, dest_path):
    with open(source_path, 'rb') as source:
        with open(dest_path, 'wb') as dest:
            dest.write(source.read())


def main():
    file_path = 'data.txt'

    read_file(file_path)
    add_new_lines(file_path)
    print_lines(file_path)
    copy_file_binary(file_path, "copy.txt")


if __name__ == '__main__':
    main()