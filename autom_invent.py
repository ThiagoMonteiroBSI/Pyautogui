import pyautogui
import time

time.sleep(3)   


pyautogui.click(79, 517)
time.sleep(3)
pyautogui.hotkey('ctrl', 'c')

time.sleep(2)
pyautogui.click(250, 13)
time.sleep(3)
pyautogui.click(158, 491)
time.sleep(1)

pyautogui.click(183, 354)

time.sleep(3)
pyautogui.click(189, 342)
time.sleep(4)
pyautogui.hotkey('ctrl', 'v')
time.sleep(3)
pyautogui.press('tab')

time.sleep(3)
pyautogui.moveTo(318, 405)
time.sleep(3)
pyautogui.dragTo(424, 405, duration=0.5, button='left')
time.sleep(3)
pyautogui.hotkey('ctrl', 'c')
time.sleep(3)
pyautogui.click(112, 17)
time.sleep(3)
pyautogui.press('right', presses=2)
ime.sleep(3)
pyautogui.hotkey('ctrl', 'v')
time.sleep(3)
pyautogui.press('left', presses=2)

#https://pergamumweb.com.br/pergamumweb_ifc/home_geral/index.jsp