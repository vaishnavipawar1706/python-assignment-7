# why do we write the condion:

# if__name__ == "__main__":

'''To ensure that a block of code executes only when the python file is run directly
    and does not execute the file is imported as a module
    
    It prevents that code from running automatically when the file is imported as a
    module into another python program'''

# def fun():
#     print("Hello")

# if __name__ == "__main__":       # Starter
#     fun()

def fun(a,b):
    return a*b

def main():
    print(fun(5,6))
    
if __name__ == "__main__":
    main()

