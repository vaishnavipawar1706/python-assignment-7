# what is meaning of __main__ in python execution?
'''if __name__ == "__main__" 
    means execute the code only when the python file is run directly
    not when it is imported as a module'''

def fun():
    print("Hello!")

if __name__ == "__main__":
    fun()

