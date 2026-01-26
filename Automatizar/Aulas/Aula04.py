import pyautogui
import time

#Acessando Fabrik opção Ordem de compra para consultas


time.sleep(3)
print(pyautogui.position())
#Acessando Fabrik
pyautogui.press('win')
pyautogui.write("Fabrik", interval= 1)
pyautogui.press("enter")
time.sleep(5)

#Entrando no Programa
time.sleep(5)
pyautogui.doubleClick(61,223)
time.sleep(3)
pyautogui.click(908,227)
pyautogui.write("P", interval=0.05)
time.sleep(5)
pyautogui.click(694,264)
pyautogui.write("Ti.lvr", interval=1)
pyautogui.press('tab')
time.sleep(2)
pyautogui.write('TIlvr!25', interval=1)
pyautogui.press('enter')

#Dentro do programa
time.sleep(3)
pyautogui.doubleClick(895,338)  
time.sleep(3)
pyautogui.click(72,48)
time.sleep(1)
pyautogui.click(72,80)






