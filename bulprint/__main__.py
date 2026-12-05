from __init__ import *
import sys
if len(sys.argv) > 1:
    arg = ' '.join(sys.argv)
    exec(arg)