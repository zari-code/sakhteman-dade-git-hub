class Queue:
    def __init__(self ,max = 100):
        self.list=[None]* max
        self.front = -1
        self.rear = -1
    def insert(self,x):
        if self.rear >= len(self.list) -1 :  #استثنا پر بودن
            print("Queue is Full")
            return
        if  self.front == -1 :  #استثنا خالی بودن
            self.front+= 1 
            self.rear+= 1
            self.list[list.rear] = x
            return
        self.rear+= 1   #استثنا حالت معمولی
        self.list[self.rear] = x
    def Del(self):  #استثنا خالی بودن
        if self.front == -1 :
            print("Queue is empty")
            return     
        if  self.front == self.rear : #استثنا پر بودن
            k = self.list[self.front]
            self.front = -1
            self.rear = -1
            return k
        k = self.list[self.front] #حالت معمولی
        self.front+= 1
        return k
    
    

    
    

