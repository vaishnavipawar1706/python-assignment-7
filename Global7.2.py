# why should excessive use of global variables be avoided in large programs?

'''Reduce Code readabilty
   creates unwanted side effects
   Make code less reusable
   Harder to maintain,debug,understand and reuse'''

# so in below ex.both func modify count.in large program with any func,
# it can become difficult to know which func changed its value
count = 0
def increment():
    global count
    count += 1

def reset():
    global count
    count = 0

