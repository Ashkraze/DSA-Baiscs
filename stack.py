#using list as a stack

stack_l = []
stack_l.append("akash.com")
stack_l.append("theog.com")
stack_l.append("thegodji.com")

#print(stack_l)

#we can use this to remove and print out the element
#print(stack_l.pop())

#we can use this to read the last element
#print(stack_l[-1])

#collections.deque 
# They are implemented as doubly linked list

from collections import deque

stack = deque()

#stack fx
#print(dir(stack))

#to append
stack.append("jatji.com")
stack.append("django.com")
stack.append("oatsandmilk.com")

#to print
print(stack)

#to pop
print(stack.pop())

#following 