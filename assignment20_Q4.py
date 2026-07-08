# small capital num

import threading



def countsmall(str):
    print("thread id of small is :",threading.get_ident())
    print("name of thread : small")
    
    count=0
    for i in str:
         if i.islower()==True:       
                count=count+1
    print("count of small char",count)            
    print("__"*15)



    
    


def countcpaital(str):
    print("thread id of capital is :",threading.get_ident())
    print("name is of thread is : capital")


    count=0
    for i in str:
              if i.isupper()==True:       
                     count=count+1
    print("count of capital char",count)       
    print("__"*15)

def dig(str):
    print("thread id of digit is :",threading.get_ident())
    print("name is of thread is: digits")


    count=0
    for i in str:
                    if i.isdigit()==True:       
                           count=count+1
    print("count of digits char",count)     
    print("__"*15)

               
     
      

    
def main():


    string=input("enter the string :")
    print("__"*15)
    



    small=threading.Thread(target=countsmall,args=(string,))
    small.start()
    small.join()


    capital=threading.Thread(target=countcpaital,args=(string,)) 
    capital.start()
    capital.join() 


    digits=threading.Thread(target=dig,args=(string,))   
    digits.start()
    digits.join() 


    
    print("exit from main")

if __name__=="__main__":
     main()