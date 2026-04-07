import pyautogui
import os

print("--- กด Ctrl + C เพื่อหยุดโปรแกรม ---")

try:
    while True:
        # ดึงค่าตำแหน่งเมาส์ปัจจุบัน
        x, y = pyautogui.position()
        
        # ดึงค่าสีตรงที่เมาส์ชี้ (เผื่อใช้เช็คสีปุ่ม)
        pixelColor = pyautogui.screenshot().getpixel((x, y))
        
        # แสดงผลแบบบรรทัดเดียว (จะได้ไม่รก)
        position_str = f'X: {str(x).ljust(4)} Y: {str(y).ljust(4)} | RGB: {str(pixelColor)}'
        print(position_str, end='')
        print('\b' * len(position_str), end='', flush=True)
        
except KeyboardInterrupt:
    print('\nหยุดการเช็คพิกัดแล้ว')