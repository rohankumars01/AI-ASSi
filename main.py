import os
import eel

#it is used to import fuc from that file
from engine.features import *
from engine.command import * 


def start():
    
    eel.init('www')

    playAssistantSound()
    os.system('start msedge.exe --app="http://localhost:8000/index.html"')

    eel.start('index.html', mode=None, host='localhost', block=True)

# to create in exe file