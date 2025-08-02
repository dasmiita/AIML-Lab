print("smita")

#tuples
prices=(23,45,22,43,53)
max_price=max(prices)
min_price=min(prices)

print(max_price)
print(min_price)

print(sum(prices))

new_list=list(prices)
new_list.append(300)

avg = sum(new_list)/len(new_list)
print(avg)  

#dictionary 
city = { 
    "dilli" : 100,
    "kolkata" : 200
}

city["mumbai"]=302
high = max(city, key=city.get)
print(high)

present = "london" in city
print(present)