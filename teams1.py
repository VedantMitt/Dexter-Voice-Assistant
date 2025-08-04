import os
import time
from time import sleep
try:
    import os
    import pyautogui
    import time
    from time import sleep
    from datetime import datetime



    os.startfile("C:\\Users\\vedan\\AppData\Local\\Microsoft\\Teams\\current\\Teams.exe")
    sleep(8)

    then=2
    while then == 2:
        then=then+1
        now = 1
        if now == 1 :
            # pyautogui.leftClick(597, 1059)  # teams
            # sleep(5)
            # pyautogui.leftClick(66,170) #teams
            # sleep(5)
            # pyautogui.leftClick(355, 379)  #9-h
            # sleep(3)
            # pyautogui.leftClick(1665,755)#meeting details
            # sleep(7)
            # pyautogui.leftClick(1748, 106)  # meeting details
            # sleep(7)
            pyautogui.leftClick(1744,97)#join
            sleep(7)
            pyautogui.leftClick(1136,475)#mute
            sleep(7)
            pyautogui.leftClick(1474,768)#final join
            now=now+1
            pyautogui.press("Down")
except Exception as e :
    print(e)