#تکه برنامه ای بنویسید که دارای تابع پیچیدگی زمانی زیر باشد
#F(n) = 3n**2 + 4n-8 ____ 4(n-2)
#    for i in range(n):
#        for i in range(n):
#            print(i)
#            print(j)
#            print(i+j)
 #   for i in range(n-2)
 #       a=b 
 #       b=c 
 #       c=d 
 #       d=e

n = int(input("n را وارد کنید: "))

for i in range(n):
    for j in range(n):
        print(i)
        print(j)
        print(i + j)

for i in range(n - 2):
    a = b
    b = c
    c = d
    d = e

