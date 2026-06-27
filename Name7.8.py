# Explain what happens to __name__:
# When a python file is executed directly

__name__ == "__main__"  # This indicates that the file is the main program being executed

# when the same file is imported as a module

'''__name__ is set to the modules name, and the code inside 
    if__name__  == "__main__": is not executed'''

