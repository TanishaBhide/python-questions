""" Max,min,sort,mean,reverse,multiply 2D"""
import numpy as np
def Max_arr(array):
    M=np.max(array)
    print(M)
def Min_arr(array):
    m=np.min(array)
    print(m) 
def sort_arr(array):
    s=np.sort(array)
    print(s)
def mean_arr(array):
    Mean=np.mean(array)
    print(Mean)
def rev_arr(array):
    rev=np.flipud(array)
    print(rev)
def mul_2D(x,y):
    mul=np.multiply(x,y)
    print(mul)

n=int(input("Enter number of elements"))
array_old=list(map(int,input("\n Enter the elements").strip().split()))
array=np.array(array_old)
choice=int(input("Make a choice\n 1.Maximum\n 2.Minimum\n 3.Sort\n 4.Mean\n 5.Reverse\n 6.Multiply 2D array"))
if choice==1:
    Max_arr(array)  
elif choice==2:
    Min_arr(array)
elif choice==3:
    sort_arr(array)
elif choice==4:
    mean_arr(array)
elif choice==5:
    rev_arr(array)
else:
    print("Wrong choice made")
    # UNABLE TO MULTPLY 2D ARRAY. 
    """elif choice==6:
    x=np.array([2,3,4],[10,20,30])#2x3 matrix
    y=np.array([2,4],[4,7],[10,50]) #3x2 matrix
    mul_2D(x,y) """