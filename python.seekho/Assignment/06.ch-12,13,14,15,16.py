# Practice Questions

# 1. Find the Intersection (common elements) of Two List.
set()
list1 = [1,2,3,4,5]
list2 = [3,4,5,6,7]
common = list(set(list1)& set(list2))
print(common)        # Output: [3,4,5]

# Intersection()
list1 = [1,2,3,4,5]
list2 = [3,4,5,6,7]
common = set(list1).intersection(list2)
print(list(common))     # Output: [3,4,5]

# for loop
list1 = [1,2,3,4,5]
list2 = [3,4,5,6,7]
common = []
for item in list1:
    if item in list2:
        common.append(item)
print(common)       # Output: [3,4,5]

# using list comprehension
list1 = [1,2,3,4,5]
list2 = [3,4,5,6,7]
def common(list1,list2):
    return[item for item in list1 if item in list2]
print(common(list1, list2))      # Output: [3,4,5]

# 2. Find the most frequent Element in a List.
# for loop/item
my_list = [1,2,3,3,4,5,5,2,3,4,5,7,7,8,]
max_count = 0
most_frequent = None
for item in my_list:
    count = my_list.count(item)
    if count > max_count:
        max_count = count
        most_frequent = item
print("Most frequent element:", most_frequent)      # Output: 3

# Use of Dict
my_list = [1,2,3,3,4,5,5,2,3,4,5,7,7,8,]
freq = {}
for item in my_list:
    freq[item] = freq.get(item,0)+1
most_freq = max(freq, key=freq.get)
print("Most frequent element:", most_freq)      # Output: 3

# 3. Find Cumulative sum of a list.
#  for loop
my_list =[1,2,3,4]
cumulative_sum =[]
total = 0
for num in my_list:
    total = total + num
    cumulative_sum.append(total)
print(cumulative_sum)       # [1, 3, 6, 10]

# List comprehension
my_list =[1,2,3,4]
cum_sum = [sum(my_list[:i+1]) for i in range(len(my_list))]
print(cum_sum)      # Output: [1, 3, 6, 10]

# 4. Remove Duplicates from a list - 2 Methods.
# using set()
my_list = [1,2,2,3,4,4,5]
unique_list = list(set(my_list))
print(unique_list)      # Output: [1, 2, 3, 4, 5]

# using for loop
unique_list = []
for item in my_list:
    if item not in unique_list:
        unique_list.append(item)
print(unique_list)      # Output: [1, 2, 3, 4, 5]

# def function
fruits = ["apple","banana","grapes","banana","orange","grapes"]
def remove_duplicates(lst):
    unique = []
    seen = set()
    for item in lst:
        if item not in seen:
            unique.append(item)
            seen.add(item)
    return unique
print(remove_duplicates(fruits))    # Output: ['apple', 'banana', 'grapes', 'orange']

# 5. Find the index of an element in a tuple.
tuple1 = ("Gunjan",)
# index:   012345
# -ve:     654321
print(tuple1[::])   # Output: all tuple
print(tuple1[:-3])  # Output: starting 3 alpa
print(tuple1[0:3])  # Output: Gun
print(tuple1[2])    # Output: n
print(tuple1[-2])   # Output: a
print(tuple1[-6:-4])    # Output: Gu
print(type(tuple1))

tuple2 = (10,20,30,40,50,60)
result = tuple2.index(50)
print(result)  
result = tuple2.index(20)
print(result)       # Output: 4,1

# def function used
my_tuple = (1,2,3,4)
def find_index(tup, elem):
    return tup.index(elem) if elem in tup else -1
print(find_index(my_tuple,3))

# 6. Find the most frequent value in dictionary.

for loop
my_dict = {'a':1,'b':2,'c':2,'d':4,'e':3,'f':5}
count_dict = {}
for values in my_dict.values():
    if values in count_dict:
        count_dict[values] +=1
    else:
        count_dict[values]=1
most_freq = max(count_dict,key=count_dict.get)
print(most_freq)        # Output: 2

# max() + count()
my_dict = {'a':1,'b':2,'c':2,'d':4,'e':3,'f':5}
values = list(my_dict.values())
most_freq = max(values, key=values.count)
print(most_freq)        # Output: 2


my_dict = {'a':1,'b':2,'c':2,'d':4,'e':3,'f':5}
def most_freq(dct):
    frequency = {}
    for value in dct.values():
        if value not in frequency:
            frequency[value] = 0 
        frequency[value] += 1
    max_value = max(frequency, key=frequency.get)
    return max_value
print(most_freq(my_dict))   # Output: 2

# 7. Merge dictionaries with summation.
# for loop
my_dict1 = {
    "name": "Gunjan",
    "age": "21"
}
my_dict2 = {
    "grade": "A+",
    "level": "basic"
}
my_dict = {}
for key, value in my_dict1.items():
    my_dict[key] = value
    
for key, value in my_dict2.items():
    if key in my_dict:
        my_dict[key] += value
    else:
        my_dict[key] = value
print(my_dict)      # Output: {'name': 'Gunjan', 'age': '21', 'grade': 'A+', 'level': 'basic'}

# get()
for key, value in my_dict1.items():
    my_dict[key] = value
for key, value in my_dict2.items():
    my_dict[key] = my_dict.get(key,0) + value
print(my_dict)

# 8. Flatten a Nested Dictionary.
my_dict = {'a':{'b':{'c':42},'d':7},'e':10}
def flatten_dict(my_dict, parent_key='', sep = '.'):
    items = {}  # initialize empty dict to store flattened items
    for key, value in my_dict.item():
        # combine current key with parent key
        new_key = f"{parent_key}{sep}{key}" if parent_key else key
        if isinstance(value, dict): # check if dict or not
            # recursive flatten the nested dict
            items.update(flatten_dict(value, new_key, sep))
        else:   # adding key-value to flatten dict
            items[new_key] = value
    return items
print(flatten_dict(my_dict))
    
# 9. Sort a Dictionary by values.
data = {'a':5,'b':9,'c':2,'d':7}
def sort_by_values(data):
   sorted_items = sorted(data.items(),key = lambda item: item[1])
   return {key: value for key, value in sorted_items}
print(sort_by_values(data))     # Output: {'c': 2, 'a': 5, 'd': 7, 'b': 9}

# 10. Access values from a nested dictionary. 
data = {
   "level1": {
      "level2": {
         "level3":{
            "value1": 10,
            "value2": [1,2,{"deep_key": 42}],
            "value3": {"inner_key": "target"}
         },
         "other key": 99
      },
      "list_key": [
         {"list_inner_key1": 88},
         {"list_inner_key2": {"deep_list_key":77}}
      ]
   }
}

print(data["level1"]["level2"]["level3"]["value1"])     # 1 Access value1
print(data["level1"]["level2"]["level3"]["value2"][2]["deep_key"])  # 2 Access deep_key (list ke andar dictionary)
print(data["level1"]["level2"]["level3"]["value3"]["inner_key"])    # 3 Access inner_key
print(data["level1"]["level2"]["other key"])    # 4 Access "other key"
print(data["level1"]["list_key"][0]["list_inner_key1"])     # 5 Access list_inner_key1
print(data["level1"]["list_key"][1]["list_inner_key2"]["deep_list_key"])    # 6 Access deep_list_key

