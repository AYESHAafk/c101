tree1=45
tree2=56
tree3=78
tree4=70
tree5=79
tree6=40

sum= tree1+tree2+tree3+tree4+tree5+tree6
print("the sum of all the trees is",sum)


avg=sum/6
print("the avarage hieght of the trees are ", avg)

amount=int(input("please enter your amount"))

note_1=amount//100
note_2=(amount%100)//50
note_3=((amount%100)%50)//10
note_4=(((amount%100)%50)%10)//5
note_5=((((amount%100)%50)%10)%5)//2
note_6=(((((amount%100)%50)%10)%5)%2)//1

print("100 Rs :",note_1)
print("50 Rs :",note_2)
print("10 Rs :",note_3)
print("5 Rs :",note_4)

print("2 Rs :",note_5)
print("1 Rs :",note_6)



math=float(input("enter your math resul"))
science=float(input("enter your science resul"))
english=float(input("enter your urdu resul"))
urdu=float(input("enter your english resul"))
history=float(input("enter your history resul"))

sums=math+science+english+urdu+history
print("the sum of all subjects are" , sum,"/500")

avgs=sums/5
print("the overall result is",avgs,"%")
