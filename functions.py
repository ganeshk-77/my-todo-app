FILEPATH = 'todos.txt'


def get_todos(textfile=FILEPATH):
    """ Read a text file and return the list of
    to-do items.
    """
    with open(textfile, 'r') as file_local:
        todo_list_local = file_local.readlines()
        return todo_list_local


def write_todos(todos_list_arg, filepath=FILEPATH):
    """ Write the to-do items list in the text file"""
    with open(filepath, 'w') as file_local:
        file_local.writelines(todos_list_arg)


# print(__name__)
# print(type(__name__))
if __name__ == "__main__":
    print("hello")
    print(get_todos())
