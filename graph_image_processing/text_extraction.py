import cv2
import pytesseract


def get_text(image_path) -> str:
    img = cv2.imread(image_path)
    if img is None:
        raise FileNotFoundError(image_path)

    # psm 7 = одна строка текста
    text = pytesseract.image_to_string(img, config="--psm 7")
    return text.strip()