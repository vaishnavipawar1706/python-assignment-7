# What is the meaning of __main__ in python execution?
'''__main__ is a special value assigned to the __name__ variable by the 
    python interpreter when a python file is executed directly.

    It indicates that the file is the main program being run,not an imported module
    '''
__name__ == "module_name"

print(__name__)               # __main__




