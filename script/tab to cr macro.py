import clipboard
import keyboard
import pyautogui

import time

def convert_tab_to_cr():
	pyautogui.hotkey('ctrl', 'c')
	src = clipboard.paste()
	dest = src.replace('"', '')
	dest = dest.replace('\t', '\n')
	dest = dest.replace('        ', '\n')
	clipboard.copy(dest)
	pyautogui.press('f2')
	pyautogui.hotkey('ctrl', 'a')
	pyautogui.hotkey('ctrl', 'v')
	pyautogui.press('enter')

print(pyautogui.position())

# tab to cr
keyboard.block_key('p')
keyboard.block_key('o')
while True:
	if keyboard.is_pressed('o'):
		convert_tab_to_cr()
	if keyboard.is_pressed('p'):
		pyautogui.click(278, 1334)
		convert_tab_to_cr()
		time.sleep(0.1)
		pyautogui.press('right')
		time.sleep(0.1)
		pyautogui.press('up')
		time.sleep(0.1)
		convert_tab_to_cr()
		pyautogui.click(819, 779)
		time.sleep(0.1)