#students marks performance
student = {"name":"ram","python":80,"english":60,"maths":30}
student1 = {"name":"charan","python":20,"english":60,"maths":40}
print(student)
print(student1)
for i in [student,student1]:
    print("\nstudent:",i["name"])
    print("python",i["python"])
    print("english",i["english"])
    print("maths",i["maths"])

    total = i["python"] + i["english"] + i["maths"]
    print("total:",total)
    print("average:",total/3)

    result = "pass"
    for i in [student,student1]:
        if i["python"] and i["english"] and i ["maths"] < 40:
            result = "fail"
    print("the overall result",result) 

#billing system in shops
products = []
total = 0
while True:
    product = input("enter product name")
    price = int(input("enter price"))
    quantity = int(input("enter quantity"))

    amount = price*quantity
    products.append([product,amount])
    total = total+amount

    choice = input("add another product yes/no:")
    if choice == "no":
        break

print("total bill",total)
