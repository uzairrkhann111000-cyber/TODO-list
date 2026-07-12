def task():
    task= []
    print ("------WELCOME TO TODO LIST APP------")
    
    total_task= int(input("Enter the number of tasks you want to add : "))
    for i in range (1,total_task+1):
        
        task_name= input(f"enter task{i} = ")
        task.append(task_name)
    print (f"your today's tasks are \n {task}")
    while True :
        
        operation = int(input("type 1-Add\n2-Uodate\n3-Delete\n4-view\n5-exit/stop"))         
        if operation==1:
            add=input("enter the task you want to add")
            task.append(add)
            print(f"Your new list is {task}")    
        elif operation==2:
            update= input("enter the task you want to update")
            if update in task :
                new_task = input("enter the new task")
                ind= task.index(update)
                task[ind]= new_task
        elif operation== 3:
            del_task= input("enter the task you want to delete")
            ind= task.index(del_task)
            del task[ind]
            print(f"Your TO DO list is :\n {task}")
        elif operation==4:
            print(f"your TO DO list is \n {task}")
        elif operation ==5:
            print("closing the programm......")
            break  
        else:
            print("invalid input")
    print (f"your final list is {task}")        
task()                    
                    
