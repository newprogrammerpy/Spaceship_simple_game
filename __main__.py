from core import *
import core
import easy_core as easy
from sys import argv as arguments
if len(arguments) == 1:
    arguments.append('startgame()')
arguments.pop(0)
exec(' '.join(arguments), {'__builtins__': {}, 'help': help, 'openmain': openmain, 'startgame': startgame})
