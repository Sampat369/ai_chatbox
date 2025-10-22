


import tkinter as tk
import keyboard
import time
import mss
import google.generativeai as genai
from PIL import Image
import pyautogui
import os

# Configure API key
genai.configure(api_key="AIzaSyBuhBoem9Yc1_PBNh--u4nmC2mNSRvEDhQ")







# Monitor region for screenshot
monitor = {
    "left": 0,
    "top": 0,
    "width": 1919,
    "height": 1079
}
# Setup tkinter window
root = tk.Tk()
root.attributes("-transparentcolor", "magenta")
root.attributes("-topmost", True)
root.overrideredirect(True)
root.geometry("2000x1000")

canvas = tk.Canvas(root, bg='magenta', highlightthickness=0)
canvas.pack(fill="both", expand=True)

# Circle parameters
x, y, r = 525, 669, 50
test =retest1= False
test1 =retest= False
test2=False
gotit = word=""
screenshot_path = "screen.png"
enter=l=False
while True:# python test.py
    canvas.delete("all")
    event = keyboard.read_event()
    if event.event_type == keyboard.KEY_DOWN:
        print(f"Key pressed: {event.name}")
        if event.name == 'esc':
            exit(0)
        if event.name == 'enter':
            enter=True
            l=False
            print(f"Final input word: {word}")
        elif event.name == 'alt' or event.name == 'left alt' or event.name == 'right alt':
            pass
        elif event.name == 'backspace':
            if l and len(word) > 0:
                word = word[:-1]
        elif event.name == 'space':
            word += ' '
        elif ord(event.name) >= 97 and ord(event.name) <= 122:
            word += event.name
            l=True
            retest=retest1=False
        

    #if keyboard.is_pressed('u') and keyboard.is_pressed('i') and test1:
        #test = True
    #elif not keyboard.is_pressed('u') and not keyboard.is_pressed('i'):
        #test1 = True
    # python test.py
    #design of chatbox
    canvas.create_rectangle(1919-20-300,1079-20-750+300, 1919-20,1079-20, outline="green", width=5,fill="white")
    canvas.create_rectangle(1919-20-300,1079-20-780+300, 1919-20,1079-20-750+300, outline="green", width=5,fill="lightblue")
    canvas.create_text(1919-20-300+80, 1079-20-750+300+100, anchor="nw", text="AI-Guild", fill="grey", font=("Arial", 23))
    canvas.create_text(1919-20-300, 1079-20-750+300+100+200, anchor="nw", text=">>"+word, fill="black", font=("Arial", 11))
    #vertual text
    
    #canvas.create_text(20, 20, anchor="nw", text="Gemini response:", fill="blue", font=("Arial", 12))
    #canvas.create_text(20, 40, anchor="nw", text=gotit, fill="black", font=("Arial", 12))
    current_time = time.time()
    if enter:
        if any(keyword in word.lower() for keyword in ["answer","solve","calculate"]):
            test2=True
        elif any(keyword in word.lower() for keyword in ["position", "where is", "location ", "show me"]):
            test=True
        else:
            test1=True
    if test1:    
            model = genai.GenerativeModel("gemini-2.5-flash")
            prompt = word+".Give me answer in 6 words maximum."
            
            response = model.generate_content(prompt)
            gotit = response.text.strip()
            print(gotit)
            word =""
    if test or test2 :
        with mss.mss() as sct:
            sct_img = sct.grab(monitor)
            mss.tools.to_png(sct_img.rgb, sct_img.size, output=screenshot_path)
        
        if os.path.exists(screenshot_path):
            img = Image.open(screenshot_path)
            
            model = genai.GenerativeModel("gemini-2.5-flash")
            if test2:
                prompt = word+", give me answer in one word only."
            else:
                prompt = word+", on my desktop screen in x and y coordinates only in this format: x,y. If not found, say 'not found'"
            
            response = model.generate_content([prompt, img])
            gotit = response.text.strip()
            #extract coordinates
            
            print(f"Gemini response: {gotit}")
        word =""
    if ((test1 or test2) and enter) or retest1:
        canvas.create_rectangle(1919-20-300,1079-20-780, 1919-20,1079-20-750+300-100, outline="red", width=5,fill="white")
        canvas.create_text(1919-20-300, 1079-20-780, anchor="nw", text=">>"+gotit, fill="black", font=("Arial", 13))
        retest1=True
        test1=test2=False
        enter=False
    elif (test and enter) or retest:
        if gotit != "not found":
                try:
                    x_str, y_str = gotit.split(',')
                    x, y = int(x_str), int(y_str)
                except ValueError:
                    gotit = "not found"
        canvas.create_oval(x - r, y - r, x + r, y + r, outline="red", width=3)
        retest=True
        test=False
        print("hkut")
        enter=False

    root.update() 
# python test.py