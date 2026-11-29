name=input("enter your name:")
rollno=int(input("enter your rollno:"))
print("STUDENT RESULT REPORT")
tamil=int(input("enter your tamil mark:"))
english=int(input("enter your english mark:"))
maths=int(input("enter your maths mark:"))
science=int(input("enter your science mark:"))
social=int(input("enter your social mark:"))
print("tamil mark",tamil)
print("english mark",english)
print("maths mark",maths)
print("science mark",science)
print("social mark",social)
mylist=[tamil,english,maths,science,social]
total=sum(mylist)
average=total/len(mylist)
print("ACADEMIC PERFORMANCE")
print("student name",name)
print("rollno",rollno)
print("total marks",total)
print("average",average)
if tamil>=35 and english>=35 and maths>=35 and science>=35 and social>=35:
    print("RESULT=PASS")
    if total>=450:
        print("GRADE=A")
    elif total>=350:
        print("GRADE=B")
    elif total>=250:
        print("GRADE=C")
    else:
        print("NO GRADE")
else:
    print("RESULT=FAIL")



