import pgzrun

TITLE = "Colour Changing Square Game"
HEIGHT = 500
WIDTH = 500

squarex = 200
squarey = 200

squarewidth = 50
squareheight = 50

squarecolor = "white"

def draw():
    screen.clear()
    screen.fill("black")
    screen.draw.filled_rect(Rect((squarex,squarey),(squarewidth, squareheight)), squarecolor)

    def update():
        global squareheight, squarecolor, squarewidth, squarex, squarey
        if keyboard.left:
            squarex -= 5
        if keyboard.right:
            squarex += 5
        if keyboard.up:
            squarey -= 5
        if keyboard.down:
            squarey += 5

        # change colour and size depending on position
        if squarex < 10:
            squarecolor = "red"
            squarewidth = squareheight = 10
        elif squarex > 350:
            squarecolor = "yellow"
            squarewidth = squareheight = 100
        elif squarey < 10:
            squarecolor = "blue"
            squarewidth = squareheight = 150
        elif squarey > 350:
            squarecolor = "orange"
            squarewidth = squareheight = 300
        else:
            squarecolor = "white"
            squarewidth = squareheight = 50

    # bounce left and right
    if squarex <= 0:
        squarex = 0

if squarex + squarewidth >= WIDTH:
    squarex = WIDTH - squarewidth

# bounce top and bottom and if bottom of the square has gone past the bottom of the screen fix it
if squarey <= 0:
    squarey = 0

if squarey + squareheight >= HEIGHT:
    squarey = HEIGHT - squareheight
    
pgzrun.go()