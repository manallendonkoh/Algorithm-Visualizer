import pygame
import math
from random import randint
SLIDER_CENTER=200
my_node=[]
msg="confirm node"
slide_color="blue"
count_input=0
end=None 
class confirm:
    def __init__(self,msg):
        self.msg=msg
        self.rect=pygame.Rect(420,570,80,20)
        self.rect.topleft=(420,570)
        self.color="blue"

    def display(self,surf):
        pygame.draw.rect(surf,self.color,self.rect)
        pygame.draw.rect(surf,"white",self.rect,width=1)
        pygame.font.init()
        my_font=pygame.font.SysFont("comic sans",11)
        text=my_font.render(self.msg,False,(255,255,255)) 
        surf.blit(text,(425,570))

btn=confirm(msg)

class Node:
    def __init__(self,pos_x,pos_y,type):
        self.posx=pos_x
        self.posy=pos_y
        self.mode=0
        self.type=type
        self.direction=''
        self.path_dic={}
        self.rect=pygame.Rect(pos_x-10,pos_y-10,20,20)
        self.rect.center=(pos_x,pos_y)
        self.mode_dic={0:"grey",1:"cyan",2:"green"}
        self.msg="∞"
    def draw_node(self,surf):
        pygame.draw.circle(surf,self.mode_dic[self.mode],(self.posx,self.posy),10)

class Decoy:
    #decoy then queue
    def __init__(self,msg,dic):
        self.msg=msg
        self.path_dic=dic
        self.direction=''

def initialise():
    global slide_color,count_input,my_node,msg,end
    pygame.init()
    width=1270
    height=740
    screen=pygame.display.set_mode((width,height))
    running=True
    clock=pygame.time.Clock()
    
    #random/input
    temp=None
    ready=False  
    myVal=None
    move_next=False
    rand=False
    done=False
    in_font=pygame.font.SysFont("Comic Sans",12)
    text_path=[]
    text_path2=[]
    #texts
    my_font=pygame.font.SysFont("Impact",12)
        
    #bugs
    end=None
    #slider rect
    knob_rect=pygame.Rect(SLIDER_CENTER-10,570,20,20)#for slider
    knob_rect.center=(SLIDER_CENTER,580)#for slider
    draw_edge=False
    drag=False
    #for num generator 
    my_rect_btn=[pygame.Rect(620,220,40,40),pygame.Rect(680,220,40,40),pygame.Rect(740,220,40,40),pygame.Rect(620,270,40,40),pygame.Rect(680,270,40,40),pygame.Rect(740,270,40,40),pygame.Rect(620,320,40,40),pygame.Rect(680,320,40,40),pygame.Rect(740,320,40,40),pygame.Rect(620,370,40,40),pygame.Rect(680,370,100,40)]
    user_text=''
    random_btn_rect=pygame.Rect(620,420,80,20)
    #for lines
    myLines=[]

    #display of dijkstra
    copy_arr=[]
    animation=False
    count_a=0
    

    while running:
        screen.fill("black")
        for event in pygame.event.get():
            
            if event.type==pygame.QUIT:
                running=False
            
            if event.type==pygame.KEYDOWN:
                if event.key==pygame.K_r:
                    my_node=[]
                    btn.msg="confirm node"
                    slide_color="blue"
                    btn.color="blue"
                    count_input=0
                    end=None 
                    initialise()
                if event.key==pygame.K_BACKSPACE and user_text:
                    user_text=user_text[:-1]
            if event.type==pygame.MOUSEBUTTONDOWN:
                if knob_rect.collidepoint(pygame.mouse.get_pos()):
                    drag=True
                if btn.rect.collidepoint(pygame.mouse.get_pos()):
                    if btn.msg=="confirm node":
                        btn.msg="confirm lines"
                        slide_color="grey"
                    elif btn.msg=="confirm lines":
                        btn.msg="   start"
                        ready=True
                    elif btn.msg=="   start" and done:
                        nodeArr,sequence=Dijkstra(copy_arr,myLines)
                        animation=True
                        if nodeArr:
                            btn.color="purple"
                            btn.msg="   stop"
                        else:
                            btn.color="red"
                            btn.msg="   Error"
                    elif btn.msg=="   stop":
                        btn.msg="   start"
                        btn.color="blue"

                
                for vertices in my_node:
                    if vertices.rect.collidepoint(pygame.mouse.get_pos()) and btn.msg=="confirm lines":
                        start=vertices.rect.center
                        start_vertex=vertices
                        draw_edge=True
                
                for i,j in enumerate(my_rect_btn):
                    if j.collidepoint(pygame.mouse.get_pos()) and i!=10:
                        if not myVal:
                            myVal=0
                        myVal=myVal*10+(i+1)%10
                        user_text=str(myVal)
                    elif j.collidepoint(pygame.mouse.get_pos()):
                        move_next=True
                if random_btn_rect.collidepoint(pygame.mouse.get_pos()):
                    if btn.msg=="   start":
                        for k in myLines:
                            my_rand=randint(1,100)
                            my_node[int(k[0][0])].path_dic[k[0][1]]=my_rand
                            text_path.append(in_font.render(str(my_rand),False,(255,255,255)))
                    
                            
                        ready=False
                        done=True



            if event.type==pygame.MOUSEMOTION:
                if drag and btn.msg=="confirm node":
                    offset_x=pygame.mouse.get_pos()[0]-knob_rect.x
                    if abs(offset_x)>=20 and offset_x+knob_rect.centerx>=SLIDER_CENTER and offset_x+knob_rect.centerx<=SLIDER_CENTER+180:#change for slider
                        if offset_x>0:
                            knob_rect.centerx+=30 
                        elif offset_x<0:
                            knob_rect.centerx-=30
                
            if event.type==pygame.MOUSEBUTTONUP:
                if drag:
                    drag=False
                if draw_edge:
                    for vertices in my_node:
                        if vertices.rect.collidepoint(pygame.mouse.get_pos()):
                            end=vertices.rect.center
                            end_vertex=vertices
                            if start_vertex.type<end_vertex.type:
                                temp=str(start_vertex.type)+str(end_vertex.type)
                            else:
                                temp=str(end_vertex.type)+str(start_vertex.type)
                            break
                    
                    
                    if start!=end:
                        pack=[temp,start,end,"grey"]
                        if pack not in myLines:
                            #my_node[int(temp[0:1])].path_dic[temp[1:]]=None
                            myLines.append(pack)
                            myLines=sorted(myLines)
                    draw_edge=False
            


        keys=pygame.key.get_pressed()
        if keys[pygame.K_ESCAPE]:
            running=False

        #connecting lines
        if draw_edge and btn.msg=="confirm lines":
            pygame.draw.line(screen,"gold",start,pygame.mouse.get_pos())
        #drawing nodes
        if btn.msg=="confirm node":
            init_nodes(int((knob_rect.centerx-SLIDER_CENTER)/30)+4,screen)#change for node
            
        else:
            draw_nodes(int((knob_rect.centerx-SLIDER_CENTER)/30)+4,screen)#change for node
            if len(copy_arr)!=len(my_node):
                for myNodes in my_node:
                    if myNodes not in copy_arr:
                        copy_arr.append(Decoy(myNodes.msg,myNodes.path_dic))
            
            

        if myLines:
            for line in myLines:
                pygame.draw.line(screen,line[3],line[1],line[2])

        #coords (temporary)
        pos=pygame.mouse.get_pos()
        t_s=coords(pos)
        screen.blit(t_s,(100,700))

        #node text section
        for i,N in enumerate(my_node):
            txt2=my_font.render(str(i),False,(0,0,0))
            screen.blit(txt2,(N.posx-4,N.posy-7))
            home_text=my_font.render(N.msg,False,(0,255,255))
            screen.blit(home_text,(N.posx-4,N.posy+25))#3 left 158 up


        #slider section
        pygame.draw.rect(screen,"white",(SLIDER_CENTER-10,570,200,20),border_radius=15)#change for slider
        pygame.draw.circle(screen,slide_color,(knob_rect.centerx,knob_rect.centery),10,width=3)
        s_text=draw_slider_text(knob_rect.centerx)
        screen.blit(s_text,(knob_rect.x,knob_rect.centery+15))
        btn.display(screen)

        #num gen section
        draw_numPath(screen,my_rect_btn,my_font)
        pygame.draw.rect(screen,"beige",random_btn_rect)
        r_text=in_font.render("randomize",False,(0,0,0))
        screen.blit(r_text,(635,420))
        if ready and btn.msg=="   start":
            
            i1,i2,msgs,ready=check_count(myLines)
            if ready:
                ts=in_font.render(msgs+user_text,False,(0,0,0))
                screen.blit(ts,(635,165))
                if move_next:
                    my_node[i1].path_dic[i2]=myVal
                    text_path2.append(in_font.render(str(myVal),False,(255,255,255)))
                    myVal=None
                    move_next=False
                    count_input=(count_input+1)%10
                    user_text=''
            else:
                done=True
        
        
            
        #before start
        if done:
            
            for i,val in enumerate(myLines):
                my_x=(my_node[int(val[0][0])].posx+my_node[int(val[0][1])].posx)/2
                my_y=(my_node[int(val[0][0])].posy+my_node[int(val[0][1])].posy)/2
                if my_x==my_node[int(val[0][0])].posx:
                    my_y-=60
                if my_y==my_node[int(val[0][0])].posy:
                    my_x-=50
                   
                if text_path:
                    screen.blit(text_path[i],(my_x,my_y))
                else:
                    screen.blit(text_path2[i],(my_x,my_y))
        
        help_text=in_font.render("press 'r' to restart", False,(255,255,255))
        screen.blit(help_text,(190,690))

        #animation section

        if animation:
            
            if count_a<len(myLines):
                my_result=animate(myLines[int(count_a)],None,screen,myLines,nodeArr)
                count_a+=0.01
            else:
                #print(my_node[len(my_node)-1].direction)
                my_result=animate(None,my_node[len(my_node)-1].direction,screen,myLines,nodeArr)
                my_result=True
            if my_result:
                #print(my_node[len(my_node)-1].direction)
                animation=False




        pygame.display.update()
        clock.tick(60)
    pygame.quit()




def init_nodes(n,surf):
    global my_node
    
    c=[300,250]
    a=150
    my_node=[]
    for k in range(0,n):   
        x=-a*math.sin(2*math.pi*k/n)+c[0]
        y=c[1]-a*math.cos(2*math.pi*k/n)
        my_node.append(Node(x,y,k))
        my_node[k].draw_node(surf)
        
    my_node[0].msg="0"

def draw_nodes(n,surf):
    global my_node
    c=[300,250]
    a=150
    for k in range(0,n): 
        x=-a*math.sin(2*math.pi*k/n)+c[0]
        y=c[1]-a*math.cos(2*math.pi*k/n)
        my_node[k].posx=x
        my_node[k].posy=y
        my_node[k].draw_node(surf)

def coords(position):
    pygame.font.init()
    my_font=pygame.font.SysFont("arial",10) 
    text_surface=my_font.render(f"x: {position[0]}, y: {position[1]}",True,(255,255,255))
    return text_surface
    
def draw_slider_text(c):
    pygame.font.init()
    my_font=pygame.font.SysFont("arial",10) 
    node_num=int((c-SLIDER_CENTER)/30 +4)
    text_node_surf=my_font.render(f"Node: {node_num}",False,(255,255,255))
    return text_node_surf

def draw_numPath(screen,my_rect_btn,my_font):
    count=1
    pygame.draw.rect(screen,"grey",(600,120,200,340))#outer part
    pygame.draw.rect(screen,"beige",(620,150,160,40))
    for n in my_rect_btn:
        pygame.draw.rect(screen,"beige",n)
        text_surface=my_font.render(str(count),False,(0,0,0))
        count=(count+1)%10
        screen.blit(text_surface,(n.x+15,n.y+15))
    text_surface=my_font.render("Enter",False,(0,0,0))
    screen.blit(text_surface,(my_rect_btn[10].x+15,my_rect_btn[10].y+15))

def check_count(lines):
    global count_input
    if len(lines)<=count_input:
        return None,None,None,False
    msg=lines[count_input][0][0]+' -> '+lines[count_input][0][1]+' : '
    return int(lines[count_input][0][0]),lines[count_input][0][1],msg,True

def Dijkstra(a,myLines):
    sequence=''
    if len(a)>len(myLines):
        return None
    for i,n in enumerate(a):
        for k in n.path_dic:
            if n.path_dic[k] is None:
                return None
            if n.msg=='∞' and a[int(k)].msg!='∞':
                t2=n.path_dic[k]+int(a[int(k)].msg)
                t1=n.msg
                if t1=='∞':
                    n.msg=str(t2)
                    n.direction=a[int(k)].direction+k+str(i)
                else:
                    if int(t1)>t2:
                        n.msg=str(t2)
                        n.direction=a[int(k)].direction+k+str(i)
                sequence+=a[int(k)].direction+str(i)+k
            else:
                t2=n.path_dic[k]+int(n.msg)
                t1=a[int(k)].msg
                if t1=='∞':
                    a[int(k)].msg=str(t2)
                    a[int(k)].direction=n.direction+str(i)+k
                else:
                    if int(t1)>t2:
                        a[int(k)].msg=str(t2)
                        a[int(k)].direction=n.direction+str(i)+k
                sequence+=n.direction+str(i)+k
            
    return a,sequence


def animate(line,sequence,screen,myLines,copy_arr):
    global my_node
    start=pygame.time.get_ticks()
    


    if sequence and not line:
        for i in range(0,len(sequence),2):
            for k in myLines:
                if k[0]==(sequence[i]+sequence[i+1]):
                    k[3]="green"
                    k1=k
            my_node[int(sequence[i])].mode=2
            my_node[int(sequence[i+1])].mode=2
            pygame.draw.circle(screen,my_node[int(sequence[i])].mode_dic[my_node[int(sequence[i])].mode],(my_node[int(sequence[i])].posx,my_node[int(sequence[i])].posy),10)
            pygame.draw.circle(screen,my_node[int(sequence[i+1])].mode_dic[my_node[int(sequence[i+1])].mode],(my_node[int(sequence[i+1])].posx,my_node[int(sequence[i+1])].posy),10)
            
            pygame.draw.line(screen,k1[3],k1[1],k1[2])     
        return True   

    my_node[int(line[0][0])].mode=1
    my_node[int(line[0][1])].mode=1   
    
    while not sequence:
        line[3]="cyan"
        pygame.draw.line(screen,line[3],line[1],line[2])
        if abs(pygame.time.get_ticks()-start)>=60000:
            pygame.draw.circle(screen,my_node[int(line[0][0])].mode_dic[my_node[int(line[0][0])].mode],(my_node[int(line[0][0])].posx,my_node[int(line[0][0])].posy),10)
                  
        if abs(pygame.time.get_ticks()-start)>=120000:

            pygame.draw.circle(screen,my_node[int(line[0][1])].mode_dic[my_node[int(line[0][1])].mode],(my_node[int(line[0][1])].posx,my_node[int(line[0][1])].posy),10)
            
        break
    
    my_node[int(line[0][1])].msg=copy_arr[int(line[0][1])].msg
    my_node[int(line[0][1])].direction=copy_arr[int(line[0][1])].direction
    
    if abs(pygame.time.get_ticks()-start)>=200000:
        my_node[int(line[0][0])].mode=0
        my_node[int(line[0][1])].mode=0
        line[3]="grey"
    return False
    








initialise()

##when checking-out/pushing upload to test branch before merging.
##git add .
##git commit -m <message>
##git push -u origin test (next time, drop the -u)

#when merging
#git checkout main
#git merge test
#git push origin main

