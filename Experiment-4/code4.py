import cv2
import numpy as np

# Read color image
img = cv2.imread("Experiment-4/Horse.jpeg")


# i. Color Space Conversions


# RGB
rgb = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)

# HSV
hsv = cv2.cvtColor(img, cv2.COLOR_BGR2HSV)

# Gray
gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

# Binary
_, binary = cv2.threshold(gray, 127, 255, cv2.THRESH_BINARY)

# CMY (manual conversion)
cmy = 255 - img

# CMYK conversion
B, G, R = cv2.split(img)

K = 255 - np.maximum.reduce([R, G, B])
C = (255 - R - K)
M = (255 - G - K)
Y = (255 - B - K)


# ii. Color Component Extraction


# RGB channels
R_channel, G_channel, B_channel = cv2.split(rgb)

# CMY channels
C_channel, M_channel, Y_channel = cv2.split(cmy)

# HSV channels
H_channel, S_channel, V_channel = cv2.split(hsv)


# iii. Combining Color Components


# Merge RGB
rgb_merge = cv2.merge([R_channel, G_channel, B_channel])

# Merge CMY
cmy_merge = cv2.merge([C_channel, M_channel, Y_channel])

# Merge HSV
hsv_merge = cv2.merge([H_channel, S_channel, V_channel])


# Display Images

cv2.imshow("Original", img)
cv2.imshow("RGB", rgb)
cv2.imshow("HSV", hsv)
cv2.imshow("Gray", gray)
cv2.imshow("Binary", binary)
cv2.imshow("CMY", cmy)

cv2.imshow("R Channel", R_channel)
cv2.imshow("G Channel", G_channel)
cv2.imshow("B Channel", B_channel)

cv2.imshow("RGB Merge", rgb_merge)
cv2.imshow("CMY Merge", cmy_merge)
cv2.imshow("HSV Merge", hsv_merge)

cv2.waitKey(0)
cv2.destroyAllWindows()