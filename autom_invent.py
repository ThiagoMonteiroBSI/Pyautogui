import pyautogui
import time

time.sleep(3)   


pyautogui.click(79, 517) #clica na celula 
time.sleep(3)
pyautogui.hotkey('ctrl', 'c') #copia a celula 

time.sleep(2)
pyautogui.click(250, 13) #vai pra pagina de exemplar
time.sleep(3)
pyautogui.click(158, 491) #clica em limpar
time.sleep(1)

pyautogui.click(183, 354) #clica no campo 

time.sleep(3)
pyautogui.click(189, 342)
time.sleep(4)
pyautogui.hotkey('ctrl', 'v') #cola
time.sleep(3)
pyautogui.press('tab')
 
time.sleep(3)
pyautogui.moveTo(318, 405)
time.sleep(3)
pyautogui.dragTo(424, 405, duration=0.5, button='left') #seleciona a localizacao
time.sleep(3)
pyautogui.hotkey('ctrl', 'c') #copia a loc 
time.sleep(3)
pyautogui.click(112, 17) #volta pro excel 
time.sleep(3)
pyautogui.press('right', presses=2) #anda 2 celular pra direita
time.sleep(3)
pyautogui.hotkey('ctrl', 'v') 
time.sleep(3)
pyautogui.press('left', presses=2) #volta 2 celular pra esquerda / colocar pra descer uma celula e adicionar o for

#https://pergamumweb.com.br/pergamumweb_ifc/home_geral/index.jsp