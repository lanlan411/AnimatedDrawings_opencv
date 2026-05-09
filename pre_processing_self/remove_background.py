import cv2
import numpy as np
import sys
import os


def generate_mask():
    # 1. 直接檢查參數數量
    if len(sys.argv) < 3:
        print("💡 使用方式：python remove_background.py <圖片路徑> <輸出路徑>")
        return

    input_path = sys.argv[1]
    output_dir = sys.argv[2]

    print(f"正在讀取檔案: {input_path}")

    # 2. 讀取影像
    img = cv2.imread(input_path)

    # 防呆檢查：如果 img 是空的，代表路徑給錯了
    if img is None:
        print(f"❌ 嚴重錯誤：程式找不到你指定的圖片！")
        print(f"你輸入的路徑是: {input_path}")
        print(f"請確認該路徑下真的有 image.png 這個檔案。")
        return

    # 3. 影像處理邏輯
    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    thresh = cv2.adaptiveThreshold(gray, 255, cv2.ADAPTIVE_THRESH_GAUSSIAN_C,
                                   cv2.THRESH_BINARY_INV, 11, 2)

    kernel = np.ones((5, 5), np.uint8)
    closed = cv2.morphologyEx(thresh, cv2.MORPH_CLOSE, kernel)

    mask = np.zeros_like(gray)
    contours, _ = cv2.findContours(closed, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)

    for cnt in contours:
        if cv2.contourArea(cnt) > 500:
            cv2.drawContours(mask, [cnt], -1, 255, -1)

    # 4. 決定輸出路徑
    if os.path.isdir(output_dir):
        output_fn = os.path.join(output_dir, 'mask.png')
    else:
        output_fn = output_dir

    # 5. 儲存結果
    cv2.imwrite(output_fn, mask)
    print(f"✅ 處理完成！遮罩已儲存至：{output_fn}")


if __name__ == "__main__":
    generate_mask()