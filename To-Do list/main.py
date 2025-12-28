# i can store each list as a txt file so that it can be accessed later
# each list can be stored in a dictionary with listname as key and the number of lists as its value.
# this dict can then be stored in another system file to retain data otherwise it will reset everytime program runs
# MENU SHOULD APPEAR FIRST WITH DIFFERENT FUNCTIONALITIES -> NEW, REVISIT, DELETE
import json
import os

def load_menu():
    print('************************')
    print('    CHOOSE OPERATION ')
    print('************************')
    print('  1\t NEW LIST')
    print('  2\t REVISIT LIST')
    print('  3\t DELETE LIST')
    print('  4\t EXIT')
    print('************************')

    while True:
        try:
            key = int(input("Enter your choice (key): "))
            if key in (1, 2, 3, 4):
                return key
        except ValueError:
            pass
        print("Invalid choice. Try again.")


def make_new_list():
    listname = input("Enter name your new todo list: ")

    with open(f'{listname}.txt','w') as file:
        num_of_tasks = int(input('Enter the number of tasks you want to complete:'))
        for i in range(num_of_tasks):
            file.write(f'{int(i)+1})')
            tasks = input(f'Enter task {i+1}: ') + '\n'
            file.write(tasks)
        file.close()

    # logic to save filename in data.json
    FILENAME = "data.json"
    if os.path.exists(FILENAME):
        with open(FILENAME, "r") as file:
            lists = json.load(file)
    else:
        lists = {}
    lists[listname] = f"{listname}.txt"
    with open(FILENAME, "w") as file:
        json.dump(lists, file, indent=4)
    print("File Saved")


def revisit_old_lists():
    with open('data.json', 'r') as file:
        content = json.load(file)  
    # print('DEBUG:', type(content))  
    print("Available lists:")
    for name in content:
        print("-", name)

    chosen_list = input("Enter list name to open: ")

    if chosen_list in content:
        filename = content[chosen_list]   
        with open(filename, 'r+') as file:
            old_content = file.readlines()
            # print('DEBUG:', old_content)
            num_of_tasks = int(input('Enter number of tasks to add: '))
            if num_of_tasks == 0:
                for line in old_content:
                    print(line)

            n = len(old_content)
            for i in range(num_of_tasks):
                file.write(f'{n+i + 1})')
                task = input(f'Enter task {i+1}: ')
                file.write(f'{task}\n')


def delete_lists():
    with open('data.json', 'r') as file:
        content = json.load(file)  

    print("Available lists:")
    for name in content:
        print("-", name)

    chosen_list = input("Enter list name to delete: ")
    
    if chosen_list in content:
        filename = chosen_list

        os.remove(content[filename])

        del content[chosen_list]
        print('File deleted successfully')

    with open("data.json", "w") as file:
        json.dump(content, file, indent=4)

while True:
    key = load_menu()

    if key == 1:
        make_new_list()

    elif key == 2:
        revisit_old_lists()

    elif key == 3:
        delete_lists()

    elif key == 4:
        print("Goodbye!")
        break
