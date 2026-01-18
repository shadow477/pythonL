import sys
import time
import socket

def loadingBar():
    for i in range (0,51):
        time.sleep(0.1)
        sys.stdout.write("{}[{}{}]\n".format(i, '#'* i, "."*(50-i)))
        sys.stdout.flush()
    sys.stdout.write("\n")
    
loadingBar()