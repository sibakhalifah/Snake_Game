# -*- coding: utf-8 -*-
import turtle
import time
import random
delay=0.1
score=0
high_score=0
# Set up the screen
basic_wn=turtle.Screen()
basic_wn.title('Snake Game')
basic_wn.bgcolor('lightblue') # background of screen 
basic_wn.setup(width=500,height=500)
basic_wn.tracer(0) # Turn off the screen updates

# Snake head
head=turtle.Turtle()
head.speed(0) # speed of animation
head.shape('circle')
head.color('black')
head.penup() # This allows you to move the turtle to a new position without leaving a visible trace or drawing a line.
head.goto(0,0) # when the head starts , it's on the center of the screen'
head.direction='stop'
# Pen to write on the screen
pen=turtle.Turtle()
pen.speed(0)
pen.shape('square') # not important because we won't see it
pen.color('black')
pen.penup()
pen.hideturtle()
pen.goto(0,220)
pen.write('Score: 0  High Score: 0',align='center',font=('Courier',20,'normal'))

# Methods
def move():
    if head.direction=='up':
         y=head.ycor()
         head.sety(y+20)
    if head.direction=='down':
         y=head.ycor()
         head.sety(y-20)
    if head.direction=='right':
        x=head.xcor()
        head.setx(x+20)    
    if head.direction=='left':
        x=head.xcor()
        head.setx(x-20)     
def go_up():
    if head.direction!='down':# so the snake can't move from up to down directly
        head.direction='up'  
def go_down():
    if head.direction!='up':# so the snake can't move from down to up directly
        head.direction='down' 
def go_right():
    if head.direction!='left':# so the snake can't move from left to right directly
        head.direction='right' 
def go_left():
    if head.direction!='right':# so the snake can't move from right to left directly
        head.direction='left'  
    
# Keyboard bindings  
basic_wn.listen()
basic_wn.onkeypress(go_up,'Up') 
basic_wn.onkeypress(go_down,'Down')
basic_wn.onkeypress(go_right,'Right')
basic_wn.onkeypress(go_left,'Left') 

# Create the food   
food=turtle.Turtle()
food.speed(0) # speed of animation
food.shape('square')
food.color('red')
food.penup()
food.goto(0,100) 
# No direction because food doesn't move

# Snake body
# multiple objects that keep increasing
segments=[] # at first , snake has no body so the list is empty

# Main game loop
while True:
    basic_wn.update()
    # check for a collision with the border (restart again)
    if head.xcor()<-240 or head.xcor()>240 or head.ycor()>240 or head.ycor()<-240: 
        time.sleep(0)
        head.goto(0,0) # restart the game
        head.direction='stop'
        
        # hide the segments
        for segment in segments:
            segment.goto(1000,1000)
        segments=[] # check why segments.clear() doesn't work
        score=0
        pen.clear() # so it doesn't write on the previous writing
        pen.write(f'Score: {score}  High Score: {high_score}',align='center',font=('Courier',20,'normal'))    
    # check for a collision with the itself (restart again)    
        # for segment in segments:
        #     if segment.distance(head)<20:
        #         time.sleep(0)
        #         head.goto(0,0)
        #         for segment1 in segments:
        #             segment1.hideturtle()
        #             segment1.goto(1000,1000)
        #     segments=[]   
                    
    # check for a collision with the food
    if head.distance(food)<20:
        # move food to random place on the screen
        x=random.randint(-230, 230) # the screen is 500,half of it is 250,240 is choosen so the food doesn't go outside the screen
        y=random.randint(-230, 230)
        food.goto(x,y)
        
    # if the condition is true and there is a collision:
        # Add a segment 
        new_segment=turtle.Turtle()
        new_segment.speed(0)
        new_segment.penup()
        new_segment.color('green')
        new_segment.shape('circle')
        segments.append(new_segment)
        # increase the score
        score+=10
        if score>high_score:
            high_score=score
        pen.clear() # so it doesn't write on the previous writing
        pen.write(f'Score: {score}  High Score: {high_score}',align='center',font=('Courier',20,'normal'))    
    # Move the end segment first in reverse order
    for i in range(len(segments)-1,0,-1):
        x=segments[i-1].xcor()
        y=segments[i-1].ycor()
        segments[i].goto(x,y)
    # move segment 0 to where head is
    if len(segments)>0:
        x=head.xcor()
        y=head.ycor()
        segments[0].goto(x,y)
    move()
    for segment in segments[2:]: 
        if segment.distance(head) < 20:
            
            time.sleep(1) 
            head.goto(0, 0)
            head.direction = 'stop'
            
            
            for old_segment in segments:
                old_segment.hideturtle()
                old_segment.goto(1000, 1000)
                
            segments.clear()
            score=0
            pen.clear() # so it doesn't write on the previous writing
            pen.write(f'Score: {score}  High Score: {high_score}',align='center',font=('Courier',20,'normal'))    
            break
    
    time.sleep(delay) # to not go so fast
basic_wn.mainloop() # keep the window open