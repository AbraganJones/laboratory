
from collections import deque

customers = ['C1', 'C2', 'C3', 'C4', 'C5', 'C6']

actions = ['type A', 'type B', 'bold', 'type C', 'delete']

orders = ['coffee', 'tea', 'coffee', 'bread', 'coffee', 'tea']

log = ['U3', 'U1', 'U3', 'U2', 'U1', 'U4']


# QUEUE
queue = deque(customers)

served = []

for i in range(3):
    served.append(queue.popleft())

print("QUEUE")
print("Served:", served)
print("Still waiting:", list(queue))


# STACK
stack = []

for action in actions:
    stack.append(action)

for i in range(3):
    stack.pop()

print("\nSTACK")
print("Actions remaining:", stack)


# DICTIONARY
order_count = {}

for item in orders:
    if item in order_count:
        order_count[item] += 1
    else:
        order_count[item] = 1

print("\nDICTIONARY")
for item, count in order_count.items():
    print(item, ":", count)


# SET
unique_visitors = sorted(set(log))

print("\nSET")
print("Number of unique visitors:", len(unique_visitors))
print("Unique visitors:", unique_visitors)
