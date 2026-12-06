import cv2

def create_roi(input_path, output_path, roi):
    img = cv2.imread(input_path)
    if img is None:
        raise FileNotFoundError(f"не удалось прочитать: {input_path}")

    roi_img = img[roi[1]:roi[3], roi[0]:roi[2]] # y1:y2, x1:x2
    if roi_img.size == 0:
        raise ValueError(f"пустой ROI: ({roi}) "
                         f"при размере изображения {img.shape}")

    cv2.imwrite(output_path, roi_img)
    return roi_img