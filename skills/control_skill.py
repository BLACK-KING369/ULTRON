
import pyautogui


def run(command):

    text = command.lower().strip()

    # DOUBLE CLICK - check before single click
    if "double click" in text:

        pyautogui.doubleClick()
        return "Double click done Boss."

    # MOUSE MOVEMENT
    if "mouse right" in text:
        pyautogui.moveRel(200, 0, duration=0.5)
        return "Moving mouse right Boss."

    if "mouse left" in text:
        pyautogui.moveRel(-200, 0, duration=0.5)
        return "Moving mouse left Boss."

    if "mouse up" in text:
        pyautogui.moveRel(0, -200, duration=0.5)
        return "Moving mouse up Boss."

    if "mouse down" in text:
        pyautogui.moveRel(0, 200, duration=0.5)
        return "Moving mouse down Boss."

    # SINGLE CLICK
    if text == "click" or text == "click karo":
        pyautogui.click()
        return "Clicked Boss."

    # TYPE TEXT
    if text.startswith("type ") or text.startswith("likho "):

        words = text.split(" ", 1)[1].strip()

        if not words:
            return "Please tell me what to type Boss."

        pyautogui.write(words, interval=0.03)
        return "Typing done Boss."

    return None
