def lin_sea(arr,s):
    for i in range(len(arr)):
        if arr[i]==s :
            return i
    return -1
import numpy as np
n=int(input("Enter the number of elements:"))
res=list(map(int,input("\n Enter the elements:").strip().split()))
arr=np.array(res)
print(arr)
s=int(input("Enter the search element:"))
ret=lin_sea(arr,s)
if ret !=-1 :
    print("Element", s, " found at ", ret)
else:
    print("Element not found")

