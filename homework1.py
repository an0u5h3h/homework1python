import pgzrun
TITLE = 'cool circle pattern'
WIDTH = 450
HEIGHT = 500
def draw():
    screen.fill('grey')
    r = 255
    g = 0
    b = 0
    width = WIDTH
    for i in range(100):
        radius = width // 2
        screen.draw.circle((225, 250), radius, (r, g, b))
        width -= 10
        if r == 255 and g < 255 and b == 0:
            g += 15
        elif g == 255 and r > 0 and b == 0:
            r -= 15
        elif g == 255 and b < 255 and r == 0:
            b += 15
        elif b == 255 and g > 0 and r == 0:
            g -= 15
        elif b == 255 and r < 255 and g == 0:
            r += 15
        elif r == 255 and b > 0 and g == 0:
            b -= 15
def update():
    pass
pgzrun.go()
