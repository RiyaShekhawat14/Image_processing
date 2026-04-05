import cv2
import numpy as np

# Read image
img = cv2.imread("Experiment-9/apples.jpeg")

if img is None:
    print("Image not loaded")
    exit()

rows, cols = img.shape[:2]


# 1. Scaling

scaled = cv2.resize(img, None, fx=0.5, fy=0.5)


# 2. Rotation

M_rotate = cv2.getRotationMatrix2D((cols/2, rows/2), 45, 1)
rotated = cv2.warpAffine(img, M_rotate, (cols, rows))


# 3. Flipping

flip_horizontal = cv2.flip(img, 1)
flip_vertical = cv2.flip(img, 0)
flip_both = cv2.flip(img, -1)


# 4. Translation (Affine Matrix)

M_translate = np.float32([[1, 0, 100],
                          [0, 1, 50]])

translated = cv2.warpAffine(img, M_translate, (cols, rows))


# Show Images

cv2.imshow("Original", img)
cv2.imshow("Scaled", scaled)
cv2.imshow("Rotated", rotated)
cv2.imshow("Flip Horizontal", flip_horizontal)
cv2.imshow("Flip Vertical", flip_vertical)
cv2.imshow("Flip Both", flip_both)
cv2.imshow("Translated", translated)

cv2.waitKey(0)
cv2.destroyAllWindows()