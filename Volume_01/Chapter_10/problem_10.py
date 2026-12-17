# Build a small to-do program that can add, remove and show tasks until the user types quit.

print("To Do List :       Command : (Add) (Remove) (Display) (Quit)")
print("=" * 60)

task_list = []    # Empty Task List 

while True :

    try :
        command = input("Enter Command : ").strip().lower()
    except ValueError :
        print("Invalid Command !")
    else :

        if command == "add" :

            task = input("Write : ").strip()
            task_list.append(task)              # add the task in empty list.

            print("Task Added !")

        elif command == "remove" :

            num = int(input("Enter the task number "))-1
            del task_list[num]                  # remove the task from list

            print("Task removed !")

        elif command == "display" :

            if task_list != [] :                # If list is not empty 

                print("=" * 60)       
                print(f"{'S.no':<8}{'Task'}")   # Just for Presentation
                print("=" * 60)

                index = 0                       # To determine the index of list

                while True :

                    try :
                        confirmation = task_list[index]     # Just for confirmation
                    except IndexError :
                        break
                    else :
                        print(f"{(index+1):<8}{task_list[index]}")
                        index += 1

            else :                              # If list is empty 
                print("There is no task in To do list !")

        elif command == "quit" :

            print("Thank you !")
            break

        else :
            print("Invalid Command !")

''' I know its very hard because it is low level mini project and 
    but it all based on previous concepts except 
    one concept which is ( try except else) '''

''' Try Except Else is a method to prevent error in codes.
    In this method we try something except errors like ValueError and IndexError
    if there is no error so else block runs but if there is an specific error so 
    except block runs.'''

''' I hope you understand and also it will be coverd in future chapters.'''
