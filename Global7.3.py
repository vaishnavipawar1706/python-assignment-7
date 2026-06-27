# explain use of global keyword.when should it be used?

'''The global keyword is used inside a fun to indicate that
   a variable refers to a global variable (a variable declared outside the fun)
   rather than creating a new local variable'''

#if we assign a value to a variable inside a fun,py treats it as a local variable by default

'''It should be used when a func needs to update a 
 global variable instead of creating a new local variable'''

count = 10
def update():
    count = 20
update()
print(count)

# 