from core import *
import easy_core as easy
import core
if __name__ == '__main__':
    core.os.system(f'cd /d "{core.folderpth}"' if os.name == 'nt' else f'cd "{core.folderpth}"')
    core.bulprint.print('\n\n')
    core.bulprint.print(f'starting... ({core.datetime.now().strftime("%Y/%m/%d-%H:%M:%S")}, {core.sys.executable})', time=0.5)
    core.startgame()
