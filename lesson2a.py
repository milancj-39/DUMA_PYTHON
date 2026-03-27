#lists in python
items = ["Honda","Nissan","surf","Mazda","Volkswagon"]
print(items)

#accessing list items using index
print(items[2])

#slicing in python
#slicing from index 2 to 4,we usually minus one
print(items[2 : 4])

print(items[2 : ])
print(items[ : 4])

#append/add a new list item
items.append("BMW")
print(items)

#adding a new list at a specific index
items.insert(2, "Toyota")
print(items)   