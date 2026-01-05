list=['Apple','Banana' ,'Mango','Grape','Orange']
print("Length of list:", len(list))
print("first element :", list[0])
print("last element",list[-1])
list.append('papaya')
print("Updated list" ,list)
list.remove('Orange')
print("Updated list" ,list)
list.sort()
print("sorted list")
list.pop(2)
print("Updated list" ,list)
list= list[:3]
print("sliced list:",list)
