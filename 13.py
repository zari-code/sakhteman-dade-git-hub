def del_first(self):
        if self.head is None:
            print("list is empty")
            return
        c = self.head #کپی از هد
        self.head = c.next #حرکت هد به جلو
        del c #ازاد کردن گره اول
        
    def del_last(self):
        if self.head is None:
            print("list is empty")
            return
        if self.head.next is none:
            self.del_first()
         self.del_first()
            return
        c = self.head
        while c.next.next:
            c = c.next
        del c.next 
        c.next=none
        
        def del-after(self,x)
        if self.head is none:
            print('errore')
            return
        if self.head.next is None:
            print('errore')
            return
        if self.head.data == x:
            a=self.head.next=a.next 
            del a 
            return
        c=self.head
        while c.next:
            if c.data==x
            a=c.next 
            c.next=a.next 
            del a 
            return
        c=c.next 
        print('errore not x')
        
    def del_befor(self , x):
        if self.head is None:
            print("error 0'")
            return
        if self.head.next is none:
            print("error 1'")
            return
        if self.head.data ==x:
            print("error x1'")
            return
        if self.head.next.data ==x:
            self.del_first()
            return
        if self.head.next.next is none:
            print("error 2'")
            return
        c = self.head
        while c.next.next :
            if c.next.next.Data == x:
                a = c.next
                c.next=a.next 
                del a
                return
            print("errore not x")
            
    def del_x(self,x)
    if self.head is none :
        print("error 0'") 
        return
    if self.head.data==x:
        self.del_first()
        return
    c=self.head
    while c.next :
        if c.next.data == x:
            a=c.next 
            c.next=a.next
            del a 
            return
        c=c.next 
        print("errore not found")