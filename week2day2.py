## week 2 day 2

# name = "isabel"
# height = 2.44566
# s = f"Name: {1:.2f}, height.format(name, height) "
# print(s)

strings = ['Hello', "world", 'python ']

print(''.join(strings))
print(','.join(strings))
print('\n'.join(strings))
print('-'.join(strings))
      
L = [1,2,3]
L2 = [4,5]
L.append(6)
last_item = L.pop()
index = L.index(2)
count = L.count(2)
L.extend(L2)
combined_list = L+ L2
L.insert(1,2)
L.remove(2)
L.pop(2)
