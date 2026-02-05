class stack : #خام ساخته میشود
    def __init__(self , limit = 1000):
        self.st=[]
        self.lim = limit
    def push(self , x):  #یک چیزی به داده اضافه میکند
        if len(self.st) >= self.lim:
           print("stack is full")
           return -1
        self.st.append(x)
    def pop(self):  #دیتا را کات میکند و نشان میدهد
        if len(self.st) == 0 :  #حالت استثنا خالی بودن
            print("stack is empty")
            return -1
        return self.st.pop()
    def peek(self):  #دیتا را کپی میکند و نشان میدهد
        if len(self.st) == 0 :
            print("stack is empty")
            return -1
        return self.st[-1]
def find(self,x): #ایندکس تمامی ایکس های درون پشته را بر میگرداند
    for i in range(len(self.st)):
        if self.st[i] == x :
           print(i)
def find1(self,x):  #اولین ایندکس شامل ایکس را بر میگرداند
    for i in range(len(self.st)):
        if self.st[i] == x :
           print(i)
           return
def find2(self,x):  #آخرین ایندکس شامل ایکس را بر میگرداند
    for i in range(len(self.st)-1,-1,-1) :
        if self.st[i] == x :
            print(i)
            return
def find2_n(self,x):  #حالت دوم اخرین ایندکس
    for i in range(len(self.st)):
        if self.st[i] == x :
            p=i
    print(p)         
    #متدی به کلاس پشته اضافه کنید که ان امین ایکس را در پشته یافته و بجای ان مقدار وای را قرار دهد       
def replace(self,x,y): 
    for i in range(len(self.st)):
        if self.st[i] == x :
            self.st[i]=y
                                
