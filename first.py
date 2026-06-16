# # # print('hello divyam')
# # from math import *
# # age=24
# name="divyam"
# print(name,type(name))
# a= int( input())
# b= list(range(a))
# b=name[0:4]
# print(b)
# # # n=981234
# # # num=n
# # # while num>0:
# # #     ld=num%10
# # #     print(ld)
# # #     num=num//10 
# # # count= int(log10(num)+1)
# # # print(count)
# # num=12321
# # n=num
# # rev=0

# # while n>0:
# #     ld=n%10
# #     rev=rev*10+ld
# #     n=n//10

# # print(rev)
# num=20
# result=[]
# for i in range (1,num//2):
#     if num%i==0:
#         result.append(i)
# result.append(num)

# print(result)



#selection sort

def selection(arr):
    n=len(arr)
    for i in range(0,n):
        min_ind=i
        for j in range (i+1,n):
            if arr[j]<arr[min_ind]:
                min_ind=j
        arr[i],arr[min_ind]=arr[min_ind],arr[i]


def bubble(arr):
    n=len(arr)
    for i in range(0,n):
        for j in range(0,n-i-1):
            if arr[j]>arr[j+1]:
                arr[j],arr[j+1]=arr[j+1],arr[j]
   
def insertion(arr):
    n=len(arr)
    for i in range (1,n):
        key=arr[i]
        j=i-1
        while j>=0 and arr[j]>key:
            arr[j+1]=arr[j]
            j-=1
        arr[j+1]=key
    return arr

#merge sort
def mergearr(left,right):
    result=[]
    i,j=0,0
    n,m=len(left),len(right)
    while i<n and j<m:
        if left[i]<=right[j]:
            result.append(left[i])
            i+=1
        else:
            result.append(right[j])
            j+=1
    if i<n:
        while i<n:
            result.append(left[i])
            i+=1
    if j<m:
        while j<m:
            result.append(right[j])
            j+=1
    return result
def mergesort(arr):
    if len(arr)<=1:
        return arr
    mid=len(arr)//2
    left_arr=arr[:mid]
    right_arr=arr[mid:]
    left=mergesort(left_arr)
    right=mergesort(right_arr)
    return mergearr(left,right)

#quick sort

def partition(arr,low,high):
    pivot=arr[low]
    i,j=low,high
    while i<j:
        while arr[i]<=pivot and i<=high-1:
            i+=1
        while arr[j]>=pivot and j>=low+1:
            j-=1

        if i<j:
            arr[i],arr[j]=arr[j],arr[i]
    arr[low],arr[j]=arr[j],arr[low]
    return j

def quicksort(arr,low,high):
    if low<high:
        p_index=partition(arr,low,high)
        quicksort(arr,low,p_index-1)
        quicksort(arr,p_index+1,high)
    return arr
arr=[2,5,1,3,4]
low,high=0,len(arr)-1
print(quicksort(arr,low,high))
      