l=[]
def avg(l):
    sum=0
    total_elements=len(l)
    for i in l:
        sum=sum+i
    print(sum/total_elements)
i=0        
limit=int(input('You want average of how many numbers:'))
while i!=limit:
    l.append(int(input('enter numbers:')))
    i+=1
avg(l)