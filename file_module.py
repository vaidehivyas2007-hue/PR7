# file_module.py

def write_file():
    text = input("enter text:")

    file = open("data.txt", "w")
    file.write(text)
    file.close()

    print("file created successfully")


def read_file():
    file = open("data.txt", "r")

    print("\nfile Data:")
    print(file.read())

    file.close()


def append_file():
    text = input("enter new text:")

    file = open("data.txt", "a")
    file.write("\n" + text)

    file.close()

    print("Data appended successfully")