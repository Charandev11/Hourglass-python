import random
import sys
import time

try:
    import bext
except ImportError:
    print("Install bext using: pip install bext")
    sys.exit()

PAUSE_LENGTH = 0.2
WIDE_FALL_CHANCE = 50

SCREEN_WIDTH = 79
SCREEN_HEIGHT = 17

X = 0
Y = 1

SAND = chr(9617)
WALL = chr(9608)

# Create smaller hourglass walls
HOURGLASS = set()

for i in range(18, 37):
    HOURGLASS.add((i, 1))
    HOURGLASS.add((i, 15))

for i in range(2, 4):
    HOURGLASS.add((18, i))
    HOURGLASS.add((36, i))
    HOURGLASS.add((18, 12 + i))
    HOURGLASS.add((36, 12 + i))

for i in range(6):
    HOURGLASS.add((19 + i, 4 + i))
    HOURGLASS.add((35 - i, 4 + i))

for i in range(5):
    HOURGLASS.add((24 - i, 10 + i))
    HOURGLASS.add((30 + i, 10 + i))

# Initial sand
INITIAL_SAND = set()

for y in range(5):
    for x in range(20 + y, 35 - y):
        INITIAL_SAND.add((x, y + 3))


def main():
    bext.fg('yellow')
    bext.clear()

    bext.goto(0, 0)
    print("Ctrl-C to quit.", end='')

    for wall in HOURGLASS:
        bext.goto(wall[X], wall[Y])
        print(WALL, end='')

    while True:
        allSand = list(INITIAL_SAND)

        for sand in allSand:
            bext.goto(sand[X], sand[Y])
            print(SAND, end='')

        runHourglassSimulation(allSand)


def runHourglassSimulation(allSand):

    while True:
        random.shuffle(allSand)
        sandMovedOnThisStep = False

        for i, sand in enumerate(allSand):

            if sand[Y] >= SCREEN_HEIGHT - 1:
                continue

            # Fall down
            below = (sand[X], sand[Y] + 1)

            if below not in allSand and below not in HOURGLASS:
                bext.goto(sand[X], sand[Y])
                print(' ', end='')

                bext.goto(sand[X], sand[Y] + 1)
                print(SAND, end='')

                allSand[i] = (sand[X], sand[Y] + 1)
                sandMovedOnThisStep = True

            else:
                # Fall left
                belowLeft = (sand[X] - 1, sand[Y] + 1)
                left = (sand[X] - 1, sand[Y])

                canFallLeft = (
                    belowLeft not in allSand
                    and belowLeft not in HOURGLASS
                    and left not in HOURGLASS
                    and sand[X] > 0
                )

                # Fall right
                belowRight = (sand[X] + 1, sand[Y] + 1)
                right = (sand[X] + 1, sand[Y])

                canFallRight = (
                    belowRight not in allSand
                    and belowRight not in HOURGLASS
                    and right not in HOURGLASS
                    and sand[X] < SCREEN_WIDTH - 1
                )

                fallingDirection = None

                if canFallLeft and not canFallRight:
                    fallingDirection = -1

                elif canFallRight and not canFallLeft:
                    fallingDirection = 1

                elif canFallLeft and canFallRight:
                    fallingDirection = random.choice((-1, 1))

                # Wider falling
                if random.random() * 100 <= WIDE_FALL_CHANCE:

                    belowTwoLeft = (sand[X] - 2, sand[Y] + 1)
                    belowTwoRight = (sand[X] + 2, sand[Y] + 1)

                    canFallTwoLeft = (
                        canFallLeft
                        and belowTwoLeft not in allSand
                        and belowTwoLeft not in HOURGLASS
                        and sand[X] > 1
                    )

                    canFallTwoRight = (
                        canFallRight
                        and belowTwoRight not in allSand
                        and belowTwoRight not in HOURGLASS
                        and sand[X] < SCREEN_WIDTH - 2
                    )

                    if canFallTwoLeft and not canFallTwoRight:
                        fallingDirection = -2

                    elif canFallTwoRight and not canFallTwoLeft:
                        fallingDirection = 2

                    elif canFallTwoLeft and canFallTwoRight:
                        fallingDirection = random.choice((-2, 2))

                if fallingDirection is None:
                    continue

                bext.goto(sand[X], sand[Y])
                print(' ', end='')

                bext.goto(sand[X] + fallingDirection, sand[Y] + 1)
                print(SAND, end='')

                allSand[i] = (
                    sand[X] + fallingDirection,
                    sand[Y] + 1
                )

                sandMovedOnThisStep = True

        sys.stdout.flush()
        time.sleep(PAUSE_LENGTH)

        if not sandMovedOnThisStep:
            time.sleep(1)

            for sand in allSand:
                bext.goto(sand[X], sand[Y])
                print(' ', end='')

            break


if __name__ == '__main__':
    try:
        main()
    except KeyboardInterrupt:
        sys.exit()