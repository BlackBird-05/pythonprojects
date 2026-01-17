
#prerequisies: download visual studio code and Python
#This is tested only on macOS
#save a file to the desired articles-containing folder before proceeding
import subprocess
import time

from pynput.keyboard import Controller

#If there is an error regarding a "missing module", open terminal and paste the following (without the hashtag)
#                     pip install pyautogui
#                     pip install pynput
#
#
# If the above don't work try the following
#
#                     pip3 install pyautogui
#                     pip3 install pynput


try:
    import pyautogui as p
except:
    subprocess.check_call(["pip", "install", 'pyautogui'])
    import pyautogui
    print('imported')

links = []
countries = []
tags = []
analysis = []
keyboard = Controller()

#make sure you have a .txt file (open textEdit) containing:   
# 1. The countries column in the Sheets, one on each line (no commas neccessary), name the txt file "countries.txt"
# 2. The links column in the Sheets, one on each line (no commas necessary), name the txt file "links.txt"
# 3. The file name tags column in the Sheets, one on each line (no commas necessary), name the txt file "tags.txt"
# 4. The overview column in the Sheets, one on each line (no commas necessary), name the txt file "analysis.txt"

#put these files in the same folder as this program

con = open('countries.txt', 'r')
ln = open('links.txt', 'r')
tg = open('tags.txt', 'r')
an = open('analysis.txt', 'r')

for line in con:
    line = line.rstrip("\n")
    countries.append(line)

for line in ln:
    line = line.rstrip("\n")
    links.append(line)

for line in tg:
    line = line.rstrip("\n")
    tags.append(line)

for line in an:
    line = line.rstrip("\n")
    analysis.append(line)

#Open your preferred browser in (tested on chrome only)
#For the following, command + shift + 4 to get the screen coordinates


def opentab():
    #replace x, y with the screen coordinates of the open another tab button
    p.moveTo(x, y)
    p.click()
    time.sleep(.5)

#click on the open another tab button to open another tab

def deletetab():
    time.sleep(1)
    #replace x, y with the screen coordinates of the delete tab button for the newly opened tab
    p.moveTo(x, y)
    p.click()
    time.sleep(1)

def gotolink(link):
    #replace x, y with the screen coordinates of the top search bar
    p.moveTo(x, y)
    p.click()
    p.write(link)
    p.press('enter')
    #If your internet/computer is slow, increase the time value in time.sleep()
    time.sleep(10)

def start():
    #replace x, y with the screen coordinates of the PrintFriendly Extension Icon (ensure you have it pinned)
    p.moveTo(x, y)
    p.click()
    #If your internet/computer is slow, increase the time value in time.sleep()
    time.sleep(10)
    #replace x, y with the screen coordinates of the PDF button when PrintFriendly is open
    p.moveTo(x, y)
    p.click()
    time.sleep(20)

    #p.moveTo(x, y)
    #p.click()
    #time.sleep(8)

def write(country, tag, analysis):
    p.press('left')
    time.sleep(0.5)
    if analysis != '':
        print('no an')
        keyboard.type(analysis + '_')
    keyboard.type(country + '_')
    if tag != '':
        keyboard.type(tag + '_')

    #replace x,y with the screen coordinates of the Save button when you download a file
    p.moveTo(1160, 645)
    p.click()
    time.sleep(5)

def typer(text):
    for char in text:
        p.press(char)

for i in range(len(links)):
    opentab()
    gotolink(links[i])
    start()
    write(countries[i], tags[i], analysis[i])
    deletetab()




