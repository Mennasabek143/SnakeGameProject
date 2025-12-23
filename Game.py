
import pygame
import random
import os
# Initialize pygame
pygame.init()

# Screen dimensions
screen_width = 1000
screen_height = 800
screen = pygame.display.set_mode((screen_width, screen_height))
pygame.display.set_caption("SnakeGame")


# Clock for controlling frame rate
clock = pygame.time.Clock()




#______images
#snake:
image_folder = "Assets"   # folder where your images are
image_name = "Snake.png"    # image filename
img_path = os.path.join(image_folder, image_name)
img=pygame.image.load(img_path).convert()# convert: changes it to the same pixel format as the display surface

img.set_colorkey((0, 0, 0))   # make black transparent

img =pygame.transform.scale(img ,(img.get_width()/4,img.get_height()/4))


#food:
foodImg_folder = "Assets"   # folder where your images are
foodImg_name = "Food.png"    # image filename
foodImg_path = os.path.join(foodImg_folder, foodImg_name)
food=pygame.image.load(foodImg_path).convert()

food.set_colorkey((0, 0, 0))   # make black transparent
food =pygame.transform.scale(food ,(food.get_width()/12,food.get_height()/12))

#Bug
BugImg_folder = "Assets"   # folder where your images are
BugImg_name = "Bug.png"    # image filename
BugImg_path = os.path.join(BugImg_folder, BugImg_name)
bug=pygame.image.load(BugImg_path).convert()
bug.set_colorkey((0, 0, 0))   # make black transparent
bug =pygame.transform.scale(bug ,(bug.get_width()/12,bug.get_height()/12))

#background
bgimg_folder="Assets" 
bgimg_name="BG.png"
bgimg_path=os.path.join(bgimg_folder, bgimg_name)
bg_img = pygame.image.load(bgimg_path).convert()
bg_img = pygame.transform.scale(bg_img, (screen_width, screen_height))  # fit screen

#Enemy 
enemy_folder="Assets"
enemyImg_name="Enemy.png"
enemyImg_path=os.path.join(enemy_folder,enemyImg_name)
enemy=pygame.image.load(enemyImg_path).convert()
enemy =pygame.transform.scale(enemy ,(enemy.get_width()/4,enemy.get_height()/4))
enemy.set_colorkey((0, 0, 0))
#________

snake_height=img.get_height()
snake_width=img.get_width()
#  take ~% of height amd width for head
head_height = snake_height * 0.25  # 166 * 0.25 
head_width = snake_width*0.65   
bug_width=bug.get_width()
bug_height=bug.get_height()



#____ initial score 
score=0     
agent_score=0
#___text box 
font=pygame.font.Font(None,30)#None ⇒ use Pygame’s default font
#30 ⇒ font size (integer)
text=font.render(f"Your Score : {score}",True,(255,255,255))
Agent_score=font.render(f"Agent Score : {agent_score}",True,(255,255,255))
#True: smoother edges

# Box size (based on text size)
padding = 10
box_width = text.get_width() + padding * 3
box_height = text.get_height() + padding * 2

# Box position
box_x = 10
box_y = 10

agent_box_x = screen_width - box_width - 10
agent_box_y = 10

#______Timer

game_duration = 20  # seconds
start_time = pygame.time.get_ticks()
remaining_time = game_duration - ((pygame.time.get_ticks() - start_time) // 1000)

timer_text = font.render(f"Time Left: {remaining_time}s", True, (255,255,255))

#______________________Initial state____________
level=1
running = False
level_completed=False
x=0
y=0
food_x=300
food_y=200
bug_x=350
bug_y=250

speed = 450  # pixels per second
bug_speed=100
# bug_speed_x = random.choice([-1, 1]) * bug_speed
# bug_speed_y = random.choice([-1, 1]) * bug_speed
ai_x = 700
ai_y = 500

ai_speed = 150
ai_direction = "down"

direction = "down" #default

#__________Sounds _______

GOsound=pygame.mixer.Sound('Assets/gameOver.mp3')
ate=pygame.mixer.Sound('Assets/ate.mp3')
music=pygame.mixer.Sound('Assets/GameMusic.mp3')
BugEating=pygame.mixer.Sound('Assets/Bugeating.mp3')
Gosound2=pygame.mixer.Sound('Assets/GO2.wav')





#_____________________________________Methods ____________________________________________________________
def game_over_screen():
    # music.stop()
    go_font = pygame.font.Font(None, 70)
    small_font = pygame.font.Font(None, 40)

    game_over_text = go_font.render("GAME OVER", True, (255, 0, 0))
    restart_text = small_font.render("Press R to Restart or Q to Quit", True, (255, 255, 255))

    while True:
        screen.fill((0, 0, 0))
        screen.blit(game_over_text, (screen_width//2 - game_over_text.get_width()//2, 200))
        screen.blit(restart_text, (screen_width//2 - restart_text.get_width()//2, 400))

        pygame.display.flip()

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                exit()

        keys = pygame.key.get_pressed()
        if keys[pygame.K_r]:     # Restart
            return "restart"
        if keys[pygame.K_q]:     # Quit
            pygame.quit()
            exit()

def start():
    music.play()

    st_font = pygame.font.Font(None, 70)
    st2_font = pygame.font.Font(None, 40)
    rule_font = pygame.font.Font(None, 32)

    st_txt = st_font.render("Snake Game", True, (128, 128, 192))

    rule_txt1 = rule_font.render(
        "Rules:", True, (255, 255, 255)
    )
    rule_txt2 = rule_font.render(
        "• Collect 5 food before the timer ends", True, (255, 255, 255)
    )
    rule_txt3 = rule_font.render(
        "• Watch out! Bugs reduce your score", True, (255, 100, 100)
    )
    rule_txt4 = rule_font.render(
        "• Enemy snake competes for food", True, (255, 255, 255)
    )

    st2_txt = st2_font.render(
        "Press ENTER to start the game or Q to exit",
        True,
        (128, 128, 192)
    )

    while True:
        screen.blit(bg_img, (0, 0))

        screen.blit(st_txt, (screen_width // 2 - st_txt.get_width() // 2, 150))

        # ---- RULES ----
        screen.blit(rule_txt1, (screen_width // 2 - rule_txt1.get_width() // 2, 260))
        screen.blit(rule_txt2, (screen_width // 2 - rule_txt2.get_width() // 2, 300))
        screen.blit(rule_txt3, (screen_width // 2 - rule_txt3.get_width() // 2, 335))
        screen.blit(rule_txt4, (screen_width // 2 - rule_txt4.get_width() // 2, 370))

        screen.blit(st2_txt, (screen_width // 2 - st2_txt.get_width() // 2, 450))

        pygame.display.flip()

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                exit()

        keys = pygame.key.get_pressed()
        if keys[pygame.K_RETURN]:
            return "start"
        if keys[pygame.K_q]:
            pygame.quit()
            exit()

def level1_complete_screen():
    font_big = pygame.font.Font(None, 60)
    font_small = pygame.font.Font(None, 35)

    title = font_big.render("CONGRATULATIONS!", True, (0, 255, 0))
    msg1 = font_small.render("You have completed Level 1", True, (255, 255, 255))
    msg2 = font_small.render("Press ENTER to continue to Level 2", True, (255, 255, 255))
    msg3 = font_small.render("Press Q to Quit", True, (255, 255, 255))

    while True:
        screen.fill((0, 0, 0))

        screen.blit(title, (screen_width//2 - title.get_width()//2, 200))
        screen.blit(msg1, (screen_width//2 - msg1.get_width()//2, 280))
        screen.blit(msg2, (screen_width//2 - msg2.get_width()//2, 350))
        screen.blit(msg3, (screen_width//2 - msg3.get_width()//2, 400))

        pygame.display.flip()

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                exit()

        keys = pygame.key.get_pressed()
        if keys[pygame.K_RETURN]:
            return "level2"
        if keys[pygame.K_q]:
            pygame.quit()
            exit()

def level2_complete_screen():
    font_big = pygame.font.Font(None, 60)
    font_small = pygame.font.Font(None, 35)

    title = font_big.render("CONGRATULATIONS!", True, (0, 255, 0))
    msg1 = font_small.render("You have completed Level 2 and won the game", True, (255, 255, 255))
    msg2 = font_small.render("Press ENTER to restart the game", True, (255, 255, 255))
    msg3 = font_small.render("Press Q to Quit", True, (255, 255, 255))

    while True:
        screen.fill((0, 0, 0))

        screen.blit(title, (screen_width//2 - title.get_width()//2, 200))
        screen.blit(msg1, (screen_width//2 - msg1.get_width()//2, 280))
        screen.blit(msg2, (screen_width//2 - msg2.get_width()//2, 350))
        screen.blit(msg3, (screen_width//2 - msg3.get_width()//2, 400))

        pygame.display.flip()

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                exit()

        keys = pygame.key.get_pressed()
        if keys[pygame.K_RETURN]:
            return "restart"
        if keys[pygame.K_q]:
            pygame.quit()
            exit()

#_____________________________________________RUNNING_______________________________________________




Start=start()
if Start=="start":
    running =True 
    bug_x = random.randint(0, screen_width - bug_width)
    bug_y = random.randint(0, screen_height - bug_height)
    bug_speed_x = random.choice([-1, 1]) * bug_speed
    bug_speed_y = random.choice([-1, 1]) * bug_speed


while running:
    # music.play()   


    dt = clock.tick(60) / 1000 # time since last frame in seconds(60 frame per seconds)
    #clock.tick() returns milliseconds since the previous frame.
    # we use delta to make your game behaves the same on all computers, fast or slow

    # screen.fill((0, 0, 0))# clear screen each frame


#________________________

    # bug movement :
    # Move bug
    bug_x += bug_speed_x * dt
    bug_y += bug_speed_y * dt

# Bounce on screen edges
    if bug_x <= 0 or bug_x >= screen_width - bug_width:
      bug_speed_x *= -1

    if bug_y <= 0 or bug_y >= screen_height - bug_height:
      bug_speed_y *= -1
# Clamp position (safety) ==> for bug and enemy
    bug_x = max(0, min(bug_x, screen_width - bug_width))
    bug_y = max(0, min(bug_y, screen_height - bug_height))
    ai_x = max(0, min(ai_x, screen_width - snake_width))
    ai_y = max(0, min(ai_y, screen_height - snake_height))
#________________

    # Select the image rotation to draw based on direction
    if direction == "right":
        updated_img =  pygame.transform.rotate(img,90)
        updatedEnemy_img =  pygame.transform.rotate(enemy,90)
    elif direction == "left":
        updated_img = pygame.transform.rotate(img,-90)
        updatedEnemy_img =  pygame.transform.rotate(enemy,-90)
    elif direction == "up":
        updated_img = pygame.transform.rotate(img, 180)
        updatedEnemy_img =  pygame.transform.rotate(enemy,180)
    elif direction == "down":
        updated_img = img #default
        updatedEnemy_img=enemy
    # ____draw images
    screen.blit(bg_img, (0, 0))
    screen.blit(updated_img,(x,y))
    screen.blit(food,(food_x,food_y))
    screen.blit(bug,(bug_x,bug_y))
    screen.blit(updatedEnemy_img,(ai_x,ai_y))

# Draw boxes of scores (filled)
    pygame.draw.rect(
    screen,
    (0, 0, 0),                 # box color
    (box_x, box_y, box_width, box_height))
            

    pygame.draw.rect(screen, (0, 0, 0),(agent_box_x, agent_box_y, box_width, box_height))

# Draw border
    pygame.draw.rect(
    screen,
    (255, 255, 255),           # border color
    (box_x, box_y, box_width, box_height),2)   # border thickness
    pygame.draw.rect(screen, (255, 255, 255),(agent_box_x, agent_box_y, box_width, box_height), 2)

# Draw text inside box
    screen.blit(
    text,
    (box_x + padding-2, box_y + padding))
    screen.blit(Agent_score,(agent_box_x + padding, agent_box_y + padding))
    #__________________________________________
    # ____display the level 
    level_text = font.render(f"Level: {level}", True, (255,255,0))
    screen.blit(level_text, (screen_width//2 - 30, 50))
    
    #_____________________Timer:
    timer_text = font.render(f"Time Left: {remaining_time}s", True, (255,255,255))
    current_time = pygame.time.get_ticks()
    remaining_time = game_duration - ((current_time- start_time) // 1000)
    screen.blit(timer_text, (screen_width//2 - 60, 15))
    if remaining_time <= 0:
        GOsound.play()
        Gosound2.play()
        Action =game_over_screen()
        if Action=='restart':
            level=1
            x=0
            y=0
            score=0
            agent_score=0
            speed = 450  # pixels per second
            ai_speed=150
            bug_speed=100
            game_duration = 20
            food_x= random.randint(0, screen_width - food.get_width())
            food_y= random.randint(0, screen_height - food.get_height())
            bug_x= random.randint(0, screen_width - bug_width)
            bug_y= random.randint(0, screen_height - bug_height)
            bug_speed_x = random.choice([-1, 1]) * bug_speed
            bug_speed_y = random.choice([-1, 1]) * bug_speed
            direction= "down" # default
            #restart timer:
            start_time = pygame.time.get_ticks()

    
#__________________________________


    # AI decision (hill climbing)
    dx = food_x - ai_x
    dy = food_y - ai_y

    if abs(dx) > abs(dy):
     ai_x += ai_speed * dt if dx > 0 else -ai_speed * dt
    else:
     ai_y += ai_speed * dt if dy > 0 else -ai_speed * dt

# keep AI inside screen
    ai_x = max(0, min(ai_x, screen_width - snake_width))
    ai_y = max(0, min(ai_y, screen_height - snake_height))


    #_________

# collision detection

    snakerec=pygame.Rect(x,y,snake_width,snake_height) 
    snakeHeadrec=pygame.Rect(x,y + snake_height - head_height,head_width,head_height) # default down
    foodrec=pygame.Rect(food_x,food_y,food.get_width(),food.get_height())
    bugrec=pygame.Rect(bug_x,bug_y,bug_width,bug_height)
    ai_head = pygame.Rect(ai_x, ai_y, head_width, head_height)


#________________________________________________________________________
#resize the head of snake and enemy and snake rect to match the rotated image:
    if direction == "down":
        snakeHeadrec = pygame.Rect(x, y + snake_height - head_height, head_width, head_height)
    
        #snake rec will be at the same as default
    elif direction == "up":
        snakeHeadrec = pygame.Rect(x+15, y, head_width, head_height)
    
        #snake rec will be at the same as default
    elif direction == "right":
        snakeHeadrec = pygame.Rect(x+(snake_height - head_height), y+15, head_height, head_width)
        snakerec = pygame.Rect(x, y, snake_height, snake_width)
    
    elif direction == "left":
        snakeHeadrec = pygame.Rect(x, y, head_height, head_width)
        snakerec = pygame.Rect(x, y, snake_height, snake_width)
#_______________________________________________________________________________________________________________________________________________________
    # for debugging only:
    pygame.draw.rect(screen, (255,0,0), snakeHeadrec, 2)  # snake head
    pygame.draw.rect(screen, (0,255,0), foodrec, 2)  
    pygame.draw.rect(screen,(255,255,255),snakerec,2)#2 → draws only the border but if we need filled rectangle (0)or no value 
    pygame.draw.rect(screen,(0,0,255),bugrec,2)
    # pygame.draw.rect(screen,(0,0,255),ai_head,2)
#_________________________________________________________________________________________________________________________________________________________
    # Collision Detection
    
    if ai_head.colliderect(foodrec):
        agent_score+=1
        food_x = random.randint(0, screen_width - food.get_width())
        food_y = random.randint(0, screen_height - food.get_height()-70)
    collision=snakeHeadrec.colliderect(foodrec) #: true or false
    BugCollision=snakerec.colliderect(bugrec)
    if collision  :
        # music.stop()
        ate.play()
        score+=1
        # generate new food position
        food_x = random.randint(0, screen_width - food.get_width())# to ensure the entire food image will fits inside the window.
        food_y = random.randint(0, screen_height - food.get_height()-70)

    if BugCollision:
        #make sound 
        BugEating.play()
        score-=2
        # generate new bug position
        bug_x = random.randint(0, screen_width - bug_width)# to ensure the  entire bug image will fits inside the window.
        bug_y = random.randint(0, screen_height - bug_height)
        #losing  when bug collision and score <0

        if score<0:
            GOsound.play()
            Gosound2.play()
            action = game_over_screen()
            if action == "restart":
                # music.play()
                #restart the game 
                level=1
                game_duration=20
                x=0
                y=0
                score=0
                agent_score=0
                ai_speed=150
                bug_speed=100
                speed=450
                food_x= random.randint(0, screen_width - food.get_width())
                food_y= random.randint(0, screen_height - food.get_height())
                bug_x= random.randint(0, screen_width - bug_width)
                bug_y= random.randint(0, screen_height - bug_height)
                bug_speed_x = random.choice([-1, 1]) * bug_speed
                bug_speed_y = random.choice([-1, 1]) * bug_speed
                direction= "down" # default
                #restart timer:
                start_time = pygame.time.get_ticks()
                continue
    
    #__________________ wining
    #  
    if score >=5 and level==1:
        new_action=level1_complete_screen()
        if (new_action=='level2'):
            level=2
            start_time = pygame.time.get_ticks()   # reset timer
            score = 0  
            agent_score=0                            
            ai_speed +=300                   # faster enemy
            bug_speed *=3                      # harder bugs
            bug_x= random.randint(0, screen_width - bug_width)
            bug_y= random.randint(0, screen_height - bug_height)
            bug_speed_x = random.choice([-1, 1]) * bug_speed
            bug_speed_y = random.choice([-1, 1]) * bug_speed
            game_duration=15
    elif score>=5 and level==2:
            new_action=level2_complete_screen()
            if new_action=="restart":
                level=1
                x=0
                y=0
                score=0
                agent_score=0
                speed = 450  # pixels per second
                bug_speed=100
                ai_speed=150
                game_duration=20
                food_x= random.randint(0, screen_width - food.get_width())
                food_y= random.randint(0, screen_height - food.get_height())
                bug_x= random.randint(0, screen_width - bug_width)
                bug_y= random.randint(0, screen_height - bug_height)
                bug_speed_x = random.choice([-1, 1]) * bug_speed
                bug_speed_y = random.choice([-1, 1]) * bug_speed
                direction= "down" # default
                #restart timer:
                start_time = pygame.time.get_ticks()
                continue


    #_______________________________________________________________






    #render score each frame 
    text=font.render(f"Your Score : {score}",True,(255,255,255))
    Agent_score=font.render(f"Agent Score : {agent_score}",True,(255,255,255))
    # screen.blit(text,(10,10))
    screen.blit(
    text,
    (box_x + padding-2, box_y + padding))


    pygame.display.flip()# to update each frame


    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
    
    keys = pygame.key.get_pressed()

    # Movement controls
    if keys[pygame.K_RIGHT] or keys[pygame.K_d]:
        x += speed * dt # move speed pixels per second
        direction = "right"
    if keys[pygame.K_LEFT] or keys[pygame.K_a]:
        x -= speed * dt
        direction = "left"
    if keys[pygame.K_UP] or keys[pygame.K_w]:
        y -= speed * dt
        direction = "up"
    if keys[pygame.K_DOWN] or keys[pygame.K_s]:
        y += speed * dt
        direction = "down"
    # make the snake move inside the borders of the screen :
    x = max(0, min(x, screen_width - snake_width))
    y = max(0, min(y, screen_height - snake_height))
print (snake_width,snake_height )#56 131
#Maximum allowed x = 800 - 56
#min(x, 744) → min(x, 744) = 744
#max(0, 744) → 744