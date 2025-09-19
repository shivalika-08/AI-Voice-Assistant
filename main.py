import os
import eel
from engine.features import *
from engine.command import *

eel.init('WWW')

playAssistantSound()

os.system('start chrome.exe --app="http://localhost:8000/index.html"')
eel.start('index.html', host='localhost', port=8000, block=True)
