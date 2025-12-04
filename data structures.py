fruits=['Apple','Guava','Orange','Mango']
print(fruits)
print(len(fruits))
fruits.append('Wooden Apple')
print(fruits)
print(fruits[2])
fav_fruits=fruits[1:3]
print(fav_fruits)
fruits.remove('Guava')
print("Updated fruit list : ", fruits)
fruits.pop(3)
print("Updated fruit list : ", fruits)
fruits.reverse()
print(" Reversed list :", fruits)


fruits={'Apple':'red','Orange':'orange','Banana':'yellow'}
print(print)
fruits['Amla']='Light green'
print(fruits)
fruits['Banana']='yellow-ish'
print(fruits)

fruits.pop('Banana')
print(fruits)

print(fruits.get('orange'))




def test(lst):
	result = {}
	for item in lst:
		result[item[0]] = item[1:]
	return result

students = [[1, 'Jean Castro', 'V'], [2, 'Lula Powell', 'V'], [3, 'Brian Howell', 'VI'], [4, 'Lynne Foster', 'VI'], [5, 'Zachary Simon', 'VII']]

print("\nOriginal list of lists:")
print(students)
print("\nConverted  lists to a dictionary:")
print(test(students))