# balloonpop
A carnival-style balloon popping game made with Python and the `graphics.py` library.
<img width="498" height="524" alt="image" src="https://github.com/user-attachments/assets/6fe3f648-cc64-4c6c-8441-104453a83de9" /> <br> </br>

Balloons float up the screen over a neighborhood background. Click them to pop them before they escape. Every balloon that gets away costs you a life, so pick a level and see how high you can score.
## to play:
You need Python 3 and John Zelle's `graphics.py` library.
1. Download `graphics.py` and put it in the same folder as `main.py`.
2. Run this from the project folder
3. Type your name in the terminal when it asks. The game window opens after you press Enter.

## game instructions
Pick a level, then click the balloons to pop them. You get a 3, 2, 1 countdown before each round. The round ends when time runs out or you lose all your lives.

| Level | Lives | Time |
|-------|-------|------|
| Easy | 8 | 45 seconds |
| Medium | 5 | 30 seconds |
| Hard | 3 | 20 seconds |

Balloons speed up over time, and the faster you pop in a row, the more points you earn. Every 5 balloons in a combo adds an extra point to each pop, and missing a click resets your combo.

## balloon types
| Balloon | What it does |
|---------|--------------|
| Pink and pastel | Normal balloon, 1 point |
| Yellow | Bonus balloon, 5 points |
| White | Slows the balloons down |
| Black | Speeds the balloons up |
| Green (+5) | Adds 5 seconds to the clock |
| Gold (+1) | Adds 1 life |
| Red (X) | Bomb! Popping it costs a life |

## controls
- **Mouse click** pops a balloon and presses buttons
- **P** pauses and resumes the game (click the game window first so it can see the key)

## game results
At the end of each round you see your score, popped and missed balloons, and your best combo!

- **rookie**: under 20
- **carnival pro**: 20 or more
- **you're a star!**: 40 or more
- **balloon master!!**: 60 or more
