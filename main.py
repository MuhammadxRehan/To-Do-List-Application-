# Write a Python program to create a to-do list application using file handling.


File = 'To_Do_list.txt'

def add_task():
    task = input('Enter task to Add: ')
    with open(File, 'a') as file:
        file.write(task + '\n')
    print('Task added successfully!')

def view_task():
    try:
        with open(File , 'r') as file:
            tasks = file.readlines()
            if not tasks:
                print('No tasks found0')
            else:
                print('--- Your Tasks ---')
                for i , task in enumerate(tasks ,start=1):
                    print(f'{i}.{task.strip()}')
    except FileNotFoundError:
        print('No Tasks found!')

def  delete_task():
    view_task()
    try:
        task_num = int(input('Enter task number to delete: '))
        with open(File , 'r') as file:
            tasks = file.readlines()

        if 1 <= task_num <= len(tasks):
            removed_task =   tasks.pop(task_num -1) 
            with open(File , 'w') as file:
                file.writelines(tasks)
            print(f'Task {removed_task.strip()} deleted!')
        else:
            print('Invalid tasks number!')
    except FileNotFoundError:
        print('No tasks found!')
    except ValueError:
        print('Enter a valid number!')




while True:
    print('\n---- To Do List menu ----')
    print('1. Add Task')
    print('2. View Tasks')
    print('3. Delete Task')
    print('4. Exit')

    choice= input('Enter Your choice: ')
    if choice == '1':
        add_task()
    elif choice == '2':
        view_task()
    elif choice == '3':
        delete_task()
    elif choice == '4':
        break
    else:
        print('Invalid choice.. \nTry again.')



