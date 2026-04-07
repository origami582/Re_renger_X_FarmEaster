import pyautogui
import pytesseract
import time
import keyboard
import pydirectinput
from PIL import ImageOps, Image

# --- Path Tesseract ---
pytesseract.pytesseract.tesseract_cmd = r'D:\Project_Py\Rerenger_x_event\tesseract\tesseract.exe'

def check_text_on_screen():

    my_region = (1634, 191, 251, 54)
    screenshot = pyautogui.screenshot(region=my_region)
    gray_image = ImageOps.grayscale(screenshot)
    bw_image = gray_image.point(lambda x: 0 if x < 150 else 255)

    text = pytesseract.image_to_string(bw_image, lang='eng')
    return text.strip().upper()

def start_bot():
    print("🚀 บอทเริ่มทำงาน... (กำลังตามหา PACTAR UNINT)")
    
    # แยกคำเช็ค เพื่อกันพลาดเรื่องช่องว่าง
    target_1 = "PACTAR"
    target_2 = "UNINT"

    while True:
        if keyboard.is_pressed('esc'):
            print("🛑 หยุดบอทด้วยปุ่ม Esc")
            break

        current_text = check_text_on_screen()
        clean_text = current_text.replace(" ", "")
        
        print(f"🔍 บอทอ่านได้: [{current_text}]")

        if target_1 in clean_text or target_2 in clean_text:
            print("✅ เจอแล้ว!")
            time.sleep(10)
        
        else:
            pydirectinput.press('f8')
            time.sleep(7)

if __name__ == "__main__":
    start_bot()