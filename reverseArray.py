# arr = [12,45,65,78,98]
# rvrArr = []
# print("Original Array = ", arr)
# for i in range(len(arr)-1, -1, -1):
#     rvrArr.append(arr[i])
# print("Reversed Array = ", rvrArr)




arr = [12,45,5,78,9,90,999,0,567,9876]

small = arr[0]
for i in range(0 , len(arr)-1):
    if small<arr[i+1]:
        small = arr[i+1]
print("Largest element = ", small)

# arr = [62,45,5,78,9,90,999,567,9876,0,90,9878]
# large = arr[1]
# secondL = arr[0]
# if large<secondL:
#     temp = large
#     large = secondL
#     secondL = large
# for i in range(2, len(arr)):
#     if large<arr[i]:
#         secondL = large
#         large = arr[i]
# print("Large = ", large, "Second Large = ", secondL)



arr = [2,4,5,6,7,8,8,9,3,9]
multti_arry=[]

for i in range(0,len(arr),2):
    mlt=arr[i]*arr[i+1]
    multti_arry.append(mlt)
print("result",multti_arry)

large=multti_arry[0]
sec_large=multti_arry[1]
if large<sec_large:
    temp=large
    large=sec_large
    sec_large=large

for i in range(2, len(multti_arry)):
    if large<multti_arry[i]:
        sec_large=large
        large=multti_arry[i]

print(large,sec_large)