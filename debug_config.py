import sys
import os
sys.path.append(os.path.join(os.path.dirname(__file__), '..', 'src'))

from entities.ball import Ball
from config import CONFIG

print('Config value:', CONFIG['SPLIT_HORIZONTAL_VELOCITY'])
print('Type:', type(CONFIG['SPLIT_HORIZONTAL_VELOCITY']))
