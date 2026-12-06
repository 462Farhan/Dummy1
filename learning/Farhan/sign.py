signs=["Hello","Thankyou" ,"Sorry","Please","Goodbye"]

a=input("Enter you sign:")
print(a)
for i in signs:
    if i == a:
        print("sign found !!!!", i)
        break
else:
    print("Sign not found")
        
        