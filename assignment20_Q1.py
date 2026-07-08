#threading odd even

import threading

def even_dis(num):
    for i in range(2,num+21,2):
        print("even no.s are:",i)    


def odd_dis(num):
    for i in range(1,num+20,2):
        print("odd no.s are:",i)    
            
    

    
def main():
    

    no=int(input("enter the number : "))   

    print("start even")
    even=threading.Thread(target=even_dis,args=(no,))
    even.start()
    even.join()
    print("end even")

    print("-"*15)

    print("start odd")
    odd=threading.Thread(target=odd_dis,args=(no,))  
    odd.start()
    odd.join() 
    
    print("end odd")


    
    
if __name__=="__main__":
     main()