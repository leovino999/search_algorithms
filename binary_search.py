def binary_search(list,target,sorted):
    if not sorted:
        list=bubble_sort(list)
        
    def find_median(list):
        n=len(list)
        if n%2==1:
            return -1+(n+1)//2
        else:
            return n//2
    while len(list)>0:
        med=find_median(list)
        if med<target:
            list=list[med:len(list)]
        elif med<target:
            list=list[0:med]            
        else:
            return med
        
def bubble_sort(items):
    n = len(items)

    def swap(i):
        items[i], items[i + 1] = items[i + 1], items[i]

    swapped = True
    while swapped:
        swapped = False
        i = 0
        while i < n - 1:
            if items[i] > items[i + 1]:
                swap(i)
                swapped = True
        i += 1
    n -= 1
    return items


l=[3,6,7,9,14,67,109]
print(binary_search(l,67,True))
