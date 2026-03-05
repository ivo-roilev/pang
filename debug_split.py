import sys
import os
sys.path.append(os.path.join(os.path.dirname(__file__), '..', 'src'))

import entities.ball
from config import CONFIG

print('SPLIT_HORIZONTAL_VELOCITY:', CONFIG['SPLIT_HORIZONTAL_VELOCITY'])
print('Expected: 100')

large_ball = entities.ball.Ball(100, 100, 20)
new_balls = large_ball.split()

for i, ball in enumerate(new_balls):
    print(f'Ball {i+1} velocity: x={ball.velocity["x"]}, y={ball.velocity["y"]}')
