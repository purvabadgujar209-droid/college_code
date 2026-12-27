numbers=[10,20,30,40,50]
target=int(input("enter the numner"))
for num in numbers:
    if num==target:
        print("number  found")
        break
else:
    print("Numer not found")