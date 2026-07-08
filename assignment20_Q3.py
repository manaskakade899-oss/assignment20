# oddevenlist

import threading


def exteven(num):
    print(num)
    sum=0
    for no in num:
        if no %2==0:
            sum=sum+no
    print("addition of even element in list are : ",sum)        
    


def extodd(num):
    print(num)
    sum=0
    for no in num:
        if no%2!=0:
            sum=sum+no
    print("addition of odd elements in list are :",sum)    

    
def main():


    times=int(input("enter how many numbers you want to add in list :"))

    numlist=[]

    for i in range(times):
        no=int(input("enter the number to add in list :"))
        numlist.append(no)



    evenlist=threading.Thread(target=exteven,args=(numlist,))
    oddlist=threading.Thread(target=extodd,args=(numlist,)) 

    evenlist.start()
    oddlist.start()

    evenlist.join()
    oddlist.join() 
    
    print("exit from main")

if __name__=="__main__":
     main()