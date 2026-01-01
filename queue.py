#https://www.geeksforgeeks.org/dsa/complete-roadmap-to-learn-dsa-from-scratch/
# I want to show a queue in the terminal
# I will build enqueue, dequeue, peek, isEmpty, size
# Queue is a F I F O (First In First Out) Data structure.
nums = [1,2,3,4,5]
x = 0
y = 0
def num_cycle():
    global x
    global y
    y = x%5
    x += 1
    return nums[y]

queue = []

def enqueue():
    x = num_cycle()
    queue.append(x)
    return

def dequeue():
    try:
        queue.pop(0)
    except:
        print("queue is empty")
    return

def peek():
    try:
        print(queue[0])
    except:
        print("queue is empty")
    return
def isEmpty():
    print(len(queue) == 0)
    return

def size():
    print(len(queue))
    return

print(
    "1. Enqueue\n" 
    "2. dequeue\n" 
    "3. peek\n" 
    "4. isEmpty\n" 
    "5. size()\n"
)

while True:
    step = int(input())
    if step == 1:
        enqueue()
    elif step == 2:
        dequeue()
    elif step == 3:
        peek()
    elif step == 4:
        isEmpty()
    elif step == 5:
        size()
    else:
        print("Ending program...")
        break

    # A more "Visual" print statement
    print("\n[FRONT] ", end="")
    for i in range(len(queue)):
        print(f"({queue[i]})", end=" <--- " if i < len(queue)-1 else "")
    print(" [REAR]\n")
