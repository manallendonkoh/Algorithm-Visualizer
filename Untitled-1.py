class Node:
    def __init__(self,dic,msg):
        self.dic=dic
        self.msg=msg
        self.direction=''

a=[Node({'1':4,'2':4},'0'),Node({'2':2},'*'),Node({'3':3,'4':1,'5':6},'*'),Node({'5':2},'*'),Node({'5':3},'*'),Node({},'*')]


for i,n in enumerate(a):
    for k in n.dic:
        t2=n.dic[k]+int(n.msg)
        t1=a[int(k)].msg
        if t1=='*':
            a[int(k)].msg=str(t2)
            a[int(k)].direction+=n.direction+str(i)+k
        else:
            if int(t1)>t2:
                a[int(k)].msg=str(t2)
                a[int(k)].direction=n.direction+str(i)+k

for n in a:
    print(n.direction)




