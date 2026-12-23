from graphics import *
import random
import time

# clears screen to start next scene
def clear_screen(win):
    for item in win.items[:]:
        item.undraw()

DIFFICULTIES = {
    "easy": {"speed":1.4, "growth": 0.002, "lives": 8, "seconds": 45},
    "medium": {"speed":1.8, "growth": 0.004, "lives": 5, "seconds": 30},
    "hard": {"speed":2.4, "growth": 0.006, "lives": 3, "seconds": 20}
}

def draw_box(win, x1, y1, x2, y2, fill, outline="black", width=1):
    box = Rectangle(Point(x1, y1), Point(x2, y2))
    box.setFill(fill);
    box.setOutline(outline);
    box.setWidth(width);
    box.draw(win);
    return box


def draw_circle(win, x, y, radius, fill, outline=None):
    circle = Circle(Point(x,y), radius);
    circle.setFill(fill);
    if outline is None:
        circle.setOutline(fill)
    else:
        circle.setOutline(outline)
    circle.draw(win)
    return circle

def draw_text(win, x, y, message, size=12, color="black", style="normal"):
    text = Text(Point(x,y), message)
    text.setSize(size)
    text.setTextColor(color)
    text.setStyle(style)
    text.draw(win)
                    
    return text

def draw_button(win, x1, y1, x2, y2, label, fill):
    draw_box(win, x1, y1, x2, y2, fill, "black", 2)
    draw_text(win, (x1+x2)/2, (y1+y2)/2, label, 12, "black", "bold")
    return (x1, y1, x2, y2)

def inside(click, button):
    x1, y1, x2, y2 = button
    return x1 <= click.getX() <= x2 and y1<= click.getY() <=y2

def draw_cloud(win, x, y):
    draw_circle(win, x, y, 18, "white")
    draw_circle(win, x+15, y-5, 22, "white")
    draw_circle(win, x+30, y, 18, "white")

def draw_house(win, x, wall_color, roof_color):
    draw_box(win,  x, 260, x+70, 340, wall_color)
    draw_box(win, x+52, 222, x+64, 250, "firebrick")

    roof=Polygon(
        Point(x-10, 260),
        Point(x+36, 220),
        Point(x+80, 260)
    )
    roof.setFill(roof_color)
    roof.draw(win)

    draw_box(win, x+28, 300, x+42, 340, "brown")
    draw_circle(win, x+38, 320, 2, "gold")

    for left in [x+10, x+45]:
        draw_box(win, left, 285, left + 15, 300, "lightblue")
        Line(Point(left + 7, 285), Point(left+7, 300)).draw(win)
        Line(Point(left,292), Point(left + 15, 292)).draw(win)

def draw_tree(win, x):
    draw_box(win, x-5, 370, x+5, 410, "saddlebrown", "saddlebrown")
    draw_circle(win, x, 360, 20, "forestgreen")
    draw_circle(win, x-14, 372, 14, "forestgreen")
    draw_circle(win, x+14, 372, 14, "forestgreen")


def draw_flower(win, x, y, color):
    Line(Point(x,y), Point(x,y+14)).draw(win)
    for dx, dy in [(-4,0), (4,0), (0,-4), (0,4)]:
        draw_circle(win, x + dx, y + dy, 4, color)
    draw_circle(win, x, y, 3, "yellow")

def draw_fence(win,y):
    draw_box(win, 0, y+8, 500, y+13, "white", "gray")
    for x in range(5,500,25):
        draw_box(win, x, y, x+8, y+30, "white", "gray")


#neighborhood background
def game_background(win):
    win.setBackground("lightcyan")
    #grass
    draw_box(win, 0, 340, 500, 500, "lightgreen", "lightgreen")
    #sun
    draw_circle(win, 430, 80, 35, "yellow")

    #clouds
    for x in [80, 200, 320]:
        draw_cloud(win, x, 90)

    #houses
    houses = [
        (60, "peachpuff","lightpink"),
        (170, "lavender", "plum"),
        (280, "lightyellow", "salmon"),
        (390,  "mistyrose", "lightblue")
    ]
    for x, wall, roof in houses:
        draw_house(win, x, wall, roof)

    draw_fence(win,  345)

    for x in [40, 250, 460]:
        draw_tree(win, x)

    for x in range(90, 430, 40):
        color = random.choice(["red", "hotpink", "purple", "orange"])
        draw_flower(win, x, random.randint(430, 470), color)


# picks the type of balloon and type
def pick_balloon_type():
    colors = [
        "pink", "hotpink", "lightpink",
        "plum", "lavender", "lightblue",
        "paleturquoise"
    ]
    chance = random.randint(1,20)

    if chance <= 2:
        return "white", "slow"
    elif chance <= 4:
        return "yellow", "bonus"
    elif chance <=6:
        return "black", "speed"
    elif chance == 7:
        return "red", "bomb"
    elif chance == 8:
        return "limegreen", "time"
    elif chance == 9: 
        return "gold", "life"
    return random.choice(colors), "normal"

# balloons
def create_balloon(win):
    color, balloon_type = pick_balloon_type()
    x = random.randint(40, 460)
    radius = random.randint(12,20)

    balloon = draw_circle(win, x, 540, radius, color, "white")
    shine = draw_circle(win, x-radius/3, 540-radius /3, 3, "white")

    knot = Polygon(
        Point(x-4, 540+radius),
        Point(x+4, 540+radius),
        Point (x, 548+radius)
    )
    knot.setFill(color)
    knot.draw(win)

    string = Line(Point(x, 548 + radius), Point(x,590+radius))
    string.setFill("gray")
    string.draw(win)

    parts = [balloon, shine, knot, string]

    symbols = {"bomb": "X", "time": "+5", "life": "+1"}
    if balloon_type in symbols:
        label = draw_text(win, x, 540, symbols[balloon_type], 10, "black", "bold")
        parts.append(label)

    return {
        "circle": balloon,
        "parts": parts,
        "radius": radius,
        "type": balloon_type,
        "color": color
    }

def move_balloon(balloon, dx, dy):
    for part in balloon["parts"]:
        part.move(dx, dy)

def remove_balloon(balloon):
    for part in balloon["parts"]:
        part.undraw()

#bursts when balloon pops

def create_burst(win, x, y, color): 
    pieces = []
    directions = [
        (-3,-3), (0,-4), (3,-3), (4,0), (3,3), (0,4), (-3, 3), (-4,0)
    ]
    for dx, dy in directions:
        dot = draw_circle(win, x, y, 3, color, "gray")
        pieces.append({"dot": dot, "dx": dx, "dy": dy})
    return {"pieces": pieces, "frames": 12}

def update_bursts(bursts):
    for burst in bursts[:]:
        for piece in burst["pieces"]:
            piece["dot"].move(piece["dx"], piece["dy"])
        burst["frames"] -= 1
        if burst["frames"] <= 0:
            for piece in burst["pieces"]:
                piece["dot"].undraw()
            bursts.remove(burst)

#booth
def draw_booth(win, heading):
    clear_screen(win)
    win.setBackground("skyblue")

    draw_box(win, 0, 380, 500, 500, "lightgreen", "lightgreen")

    colors = ["red", "white"]
    color_index = 0
    for x in range (70, 430, 40):
        color = colors[color_index]
        draw_box(win, x, 120, x+40, 420, color, color)
        color_index = 1-color_index

    for x in range(90, 430, 40):
        draw_circle(win, x, 120, 20, "red", "black")

    draw_box(win, 120, 35, 380, 95, "gold", "darkorange", 4)
    draw_text(win, 250, 65, heading, 20, "black", "bold")


#home screen

def menu_screen(win):
    draw_booth(win, "BALLOON POP!")

    draw_box(win, 120, 160, 370, 400, "mistyrose", "black", 2)
    draw_text(win, 250, 185, "WELCOME!", 16, "red", "bold")

    play = draw_button(win, 170, 210, 330, 245, "PLAY", "lightyellow")
    how = draw_button(win, 170, 255, 330, 290, "HOW TO PLAY", "lightblue")
    leave = draw_button(win, 170, 345, 330, 380,"QUIT", "lightpink")

    while True:
        click = win.getMouse()
        if inside(click, play):
            return "play"
        if inside(click, how):
            return "how"
        if inside(click, leave):
            return "quit"

def instructions_screen(win):
    draw_booth(win, "HOW TO PLAY")
    draw_box(win, 110, 150, 390, 400, "cornsilk", "brown", 3)

    rows = [
        ("pink", "normal = 1 point"),
        ("yellow", "bonus = 5 points"),
        ("white", "slows balloons down"),
        ("black", "speeds balloons up"),
        ("limegreen", "adds 5 seconds"),
        ("gold", "adds 1 life"),
        ("red", "bomb!!!!!! do not pop")
    ]
    y=170
    for color, meaning in rows:
        draw_circle(win, 140, y, 9, color, "black")
        draw_text(win, 260, y, meaning, 11)
        y += 27

    draw_text(win, 250, 362, "escaped balloons lose a life", 11, "red")
    draw_text(win, 250, 385, "press p to pause", 11, "blue")

    back = draw_button(win, 180, 430, 320, 470, "BACK", "pink")
    while True:
        if inside(win.getMouse(), back):
            return 

def difficulty_screen(win):
    draw_booth(win, "PICK A LEVEL")
    draw_box(win, 130, 160, 370, 400, "mistyrose", "black", 2)

    easy = draw_button(win, 170, 190, 330, 235, "EASY", "lightgreen")
    medium = draw_button(win, 170, 260, 330, 305, "MEDIUM", "khaki")
    hard = draw_button(win, 170, 330, 330, 375, "HARD", "salmon")

    while True:
        click = win.getMouse()
        if inside(click, easy):
            return "easy"
        if inside(click, medium):
            return "medium"
        if inside(click, hard):
            return "hard"

def countdown(win):
    for word in ["3", "2", "1", "POP!"]:
        message = draw_text(win, 250, 180, word, 36, "red", "bold")
        time.sleep(0.6)
        message.undraw()

def pause_game(win):
    box = draw_box(win, 130, 190, 370, 280, "white", "black", 3)
    title = draw_text(win, 250, 220, "PAUSED", 20, "black", "bold")
    hint = draw_text(win, 250, 255, "press p to resume the game!")

    started = time.time()
    while win.getKey() != "p":
        pass

    for item in [box, title, hint]:
        item.undraw()
    win.checkMouse()
    return time.time() - started

#main game
def game_scene(win, level):
    clear_screen(win)
    game_background(win)

    settings = DIFFICULTIES[level]
    speed = settings["speed"]
    lives = settings["lives"]
    time_limit = settings["seconds"]

    stats = {"score": 0, "popped":0, "missed": 0, "clicks": 0, "best_combo":0}
    combo = 0
    balloons = []
    bursts = []

    draw_box(win, 5, 5, 495, 40, "white", "gray")
    score_text = draw_text(win, 60, 22, "")
    lives_text = draw_text(win, 180, 22, "")
    combo_text = draw_text(win, 310, 22, "")
    timer_text = draw_text(win, 435, 22, "")

    countdown(win)
    win.checkMouse()
    win.checkKey()

    start_time = time.time()
    last_spawn = time.time()
    spawn_wait = 0.5

    while True:
        now = time.time()
        time_left = time_limit - (now - start_time)

        if time_left <=0 or lives <= 0:
            break

        score_text.setText("score: " + str(stats["score"]))
        lives_text.setText("lives: " + str(lives))
        combo_text.setText("combo: " + str(combo))
        timer_text.setText("time: " + str(int(time_left)))

        if now - last_spawn > spawn_wait:
            for _ in range(random.randint(1, 2)):
                balloons.append(create_balloon(win))
            last_spawn = now
            spawn_wait = random.uniform(0.5, 1.0)



        speed += settings["growth"]

        for b in balloons[:]:
            move_balloon(b, 0, -speed)

            if b["circle"].getCenter().getY()<40:
                remove_balloon(b)
                balloons.remove(b)
                if b["type"] != "bomb":
                    lives -=1
                    stats["missed"] += 1
                    combo = 0

        click = win.checkMouse()

        if click:
            stats["clicks"] += 1
            hit = False

            for b in reversed(balloons[:]):
                c = b["circle"].getCenter()
                dx = click.getX() - c.getX()
                dy = click.getY() - c.getY()

                if (dx**2 + dy**2)** 0.5 <= b["radius"]:
                    hit = True
                    remove_balloon(b)
                    balloons.remove(b)
                    bursts.append(create_burst(win, c.getX(), c.getY(), b["color"]))
                    hit = True

                    if b["type"] == "bomb":
                        lives -= 1
                        combo = 0
                        break

                    combo += 1
                    stats["popped"] += 1
                    stats["best_combo"] = max(stats["best_combo"], combo)
                    stats["score"] +=1 + combo//5

                    if b["type"] == "bonus":
                        stats["score"] += 4
                    elif b["type"] == "speed":
                        speed += 0.4
                    elif b["type"] == "slow":
                        speed = max(1.2, speed-0.7)
                    elif b["type"] == "time":
                        time_limit += 5
                    elif b["type"] == "life":
                        lives += 1
                    break
            if not hit:
                combo = 0

        update_bursts(bursts)


        if win.checkKey() =="p":
            paused_for = pause_game(win)
            start_time += paused_for
            last_spawn += paused_for

        time.sleep(0.015)

    return stats

#rank based on score

def get_rank(score):
    if score >= 60:
        return "balloon master!!"
    elif score >= 40:
        return "you're a star!"
    elif score >= 20:
        return "carnival pro"
    else:
        return "rookie"

def get_accuracy(stats):
    if stats["clicks"] == 0:
        return 0
    return round(stats["popped"]/stats["clicks"] * 100)

def confetti_show(win):
    confetti = []
    for _ in range(40):
        x = random.randint(20, 480)
        y = random.randint(-300,0)
        color = random.choice(["red", "blue", "green", "purple", "orange"])
        confetti.append(draw_circle(win, x, y, 4, color))

#confetti animation
    for _ in range(120):
        for piece in confetti:
            piece.move(0,5)
        time.sleep(0.02)

    for piece in confetti:
        piece.undraw()


#end screen
def ending_screen(win, stats, name, level):
    clear_screen(win)
    win.setBackground("lightyellow")

    for y in range(60,400,80):
        for x in [40,460]:
            color = random.choice(["pink", "lightblue", "plum", "lightgreen"])
            draw_circle(win, x, y,20, color, "black")
            Line(Point(x, y+20), Point(x, y+50)).draw(win)


    draw_text(win, 250, 60, f"{name} scored {stats['score']}!", 20, "black", "bold")
    draw_text(win, 250, 95, get_rank(stats["score"]), 16, "red", "bold")

    draw_box(win, 110, 120, 390, 330, "white", "black", 2)
    lines =[
        "level: " + level,
        "balloons popped: " + str(stats["popped"]),
        "balloons missed: " + str(stats["missed"]),
        "best combo: " + str(stats["best_combo"])
    ]
    y=150
    for line in lines:
        draw_text(win, 250, y, line)
        y += 38

    confetti_show(win)

    replay = draw_button(win, 160, 390, 340, 430, "play again", "lightgreen")
    leave = draw_button(win, 160, 445, 340, 485, "main menu", "lightpink")
    win.checkMouse()

    while True:
        click = win.getMouse()
        if inside(click, replay):
            return "play"
        if inside (click, leave):
            return "menu"

#main function
def main():
    name = input("enter name: ")
    win = GraphWin("balloon pop", 500, 500)

    while True:
        choice = menu_screen(win)

        if choice == "quit":
            break
        elif choice == "how":
            instructions_screen(win)
        else:
            level = difficulty_screen(win)
            again = "play"
            while again == "play":
                stats = game_scene(win, level)
                again = ending_screen(win, stats, name, level)

    win.close()


main()