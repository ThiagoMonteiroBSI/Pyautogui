import pyautogui
import time

time.sleep(5) 
x, y = pyautogui.position()
print(f"Posição: X={x}, Y={y}")