# """..."""
# def intersect(a, b, c) :
#     return (set(a).union(b, c))

# a = list(map(int, input().strip("[]").split(",")))
# b = list(map(int, input().strip("[]").split(",")))
# c = list(map(int, input().strip("[]").split(",")))

# print(intersect(a, b, c))

def insertionSort(lst):
    for current in range(1, len(lst)):
        hold = lst[current]
        walker = current - 1
        
        while walker >= 0 and hold < lst[walker]:
            lst[walker + 1] = lst[walker]
            walker -= 1
        
        lst[walker + 1] = hold
    
    return lst