#threading oddsum factor evensum factos

import threading


def fact(num):
    even=[]
    odd=[]
    for i in range(1,num+1):
          if num%i==0:
            if i%2==0:
                even.append(i)
            else:
                odd.append(i) 

    return even ,odd             

def addeven(num):
    print(num)
    sum=0
    for no in num:
        sum=sum+no
    print("addiotion of evenfactors are :",sum)    


def addodd(num):
    print(num)
    sum=0
    for no in num:
        sum=sum+no
    print("addiotion of oddfactors are :",sum)    

            
    

    
def main():

    no=int(input("enter the number  :  "))   
    ret1,ret2 = fact(no)
    

    evenfactor=threading.Thread(target=addeven,args=(ret1,))
    oddfactor=threading.Thread(target=addodd,args=(ret2,)) 

    evenfactor.start()
    oddfactor.start()

    evenfactor.join()
    oddfactor.join() 
    
    print("exit from main")

if __name__=="__main__":
     main()