import builtins
import time as timesleep
from datetime import datetime

def print(words:str='', time:int|float=0):
    if time == 0:
        builtins.print(words)
    else:
        builtins.print(words)
        timesleep.sleep(time)
    return id({'words': words, 'time': time})

def clock1start():
    now = datetime.now().strftime("%d/%m/%Y-%H:%M:%S")
    global TIME_STARTNOW
    TIME_STARTNOW = timesleep.time()
    return [now, round(TIME_STARTNOW, 6)]

def clock1end():
    now = datetime.now().strftime("%d/%m/%Y-%H:%M:%S")
    global TIME_STARTNOW
    endtime = timesleep.time()
    a = TIME_STARTNOW
    del TIME_STARTNOW
    return [now, round(endtime - a, 6)]

if __name__ == '__main__':
    print('example')
    print(clock1start())
    print('hello')
    print(f'{clock1end()} second to print("hello")')