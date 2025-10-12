firstList=[1,2,3,4,5]
secondList=[4,5,6,7,8]
set1=set(firstList)
set2=set(secondList)
sortedList= set1 & set2
print(tuple(sorted(sortedList)))
