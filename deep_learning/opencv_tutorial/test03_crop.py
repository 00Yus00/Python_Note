# 图像裁剪操作
import cv2

image = cv2.imread("opencv_logo.jpg")

crop = image[10:170, 40:200]  # 索引顺序是先行后列

cv2.imshow("crop", crop)
cv2.waitKey()
