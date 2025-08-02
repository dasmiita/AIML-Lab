#lists
countries = ["india", "nigeria","morocco"]
print(countries)
countries.append("america")
countries.append("england")
print(countries)
print(countries[3])
countries.sort()
print(countries)
check = "india" in countries 
print(check)

#tuple
prices = (23,45,14,24,68)
max_price=max(prices)
min_price=min(prices)
print(max_price)
print(min_price)
print(sum(prices))


product_prices_list = list(prices)
product_prices_list.append(20)

product_prices = tuple(product_prices_list)
print(product_prices)

avg = sum(product_prices)/len(product_prices)
print(avg)

#dictionary1
city = {
    "kolkata" : 50,
    "dilli" : 100,
    "bbsr" : 0
}
city["mumbai"]=56
city["patiala"] = 34
highest = max(city)
print(highest)
check1 = "london" in city
print(check1)
del city['bbsr']
print(city)

#dictionary2
marks = {
    "smi" : 90,
    "sam" : 0.0,
    "divi" : 12,
    "kunj" : 90.1,
    "ayaan" : 70,
    "shivam jha" : 20
}
marks["aniket"] = 15
marks["khushi"] = -2
print(marks)
avg1 = sum(marks.values())/len(marks)
print(avg1)
highest_marks = max(marks)
print(highest_marks)
print(sorted(marks))

#stacks
stack=[]
stack.append(10)
stack.append(20)
stack.append(30)
stack.append(40)
stack.append(50)

stack.pop(len(stack)-1)
stack.pop(len(stack)-1-1)
print(stack)
check2 = len(stack) == 0
print("Is the stack empty?", check2)

#queue
queue = []
queue.append(23)
queue.append(60)
queue.append(89)
queue.append(65)
queue.append(84)

queue.pop(len(queue)-1)
queue.pop(len(queue)-1-1)
print(queue)
check3 = len(queue) == 0
print("Is the queue empty?", check3)
print(queue)