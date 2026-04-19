
"""
---- Make management Task -----
1_ add Task
2_ view Task
3_ mark a Task complete 
3_ clear 
4_ quit
"""

def main():
 # message to user 
 message = """ What do you want 😊
1_ add Task
2_ view Task
3_ mark a Task complete 
4_ clear 
5_ quit """
 global Task 
 Task = []
 while True :
  print(message)
# get answer from user 
  answer =int( input("Choice number from 1 , 5 : "))
  match answer :
    case 1 :
        while True :
           add = input("Entre the Task , To Quit (enter) : ").strip()
           if len(add)==0 :
              break
           add_Task(add)
    case 2 : 
        view_Task()
    case 3 :
      if len(Task) == 0 :
        print('_'*50)
        print("Task is empity")
      else :
       for i , t in enumerate(Task):
            print(f" {i+1}_Task : {t["task"]}")
            print(f"complement : [{t["complement"]}]")
            print("_______")
       while True :
          choice = input("What do you want mark : ")
          if len(choice) == 0 :
             break
          if not choice.isdigit():
             print("must num")
             continue
          choice = int(choice)
          mark_Task(int(choice))
    case 4 :
        clear_Task()
        print("Task is empity 🎈")
    case 5 : 
        break 
    case _ :
       print("Invalid choice , input number from 1 to 5 ")

# 1_ add
def add_Task(task):
  Task.append({"task" : task ,"complement": '❌' })
#________________________
# 2_ view 
def view_Task():
   if len(Task) == 0 :
      print('_'*50)
      print("Task is empity")
   else :
    print("_"*50)
   for i , t in enumerate(Task):
     print(f" {i+1}_Task : {t["task"]}")
     print(f"complement : [{t["complement"]}]")
     print("_______")
   print("_"*50)
#________________________
# 3_ Mark 
def mark_Task(choice):
      Task[choice-1]["complement"] = "✅"
      print("_"*50)
      for i , t in enumerate(Task):
       print(f" {i+1}_Task : {t["task"]}")
       print(f"complement : [{t["complement"]}]")
       print("_______")
      print("_"*50)

#________________________
# 4_ clear 
def clear_Task():
   Task.clear()
#________________________

main()