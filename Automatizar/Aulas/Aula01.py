import pyautogui
import time

time.sleep(2)
pyautogui.moveTo(650,325, duration=2)
pyautogui.click()
pyautogui.write("Hello World!")


