# small capital num

import threading
import os

def dis1_50(no):
     for i in range(no,51):
          print(i,"",end="") 

def dis50_1(no):
     for i in range(-50,no):
          i=str(i)
          print(i[1:],"",end="")          
  
               
     
      

    
def main():



    t1=threading.Thread(target=dis1_50,args=(1,))
    print("starting of t1")
    t1.start()
    print("ending of t1")
    

    t2=threading.Thread(target=dis50_1,args=(0,)) 
    print("starting of t2")
    t2.start()
    print("ending of t2")
    
    
    t1.join()
    t2.join()

if __name__=="__main__":
     main()