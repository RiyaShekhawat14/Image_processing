import cv2
import numpy as np

# Read two images
img1 = cv2.imread("Experiment-5/sunflower.jpeg")
img2 = cv2.imread("Experiment-5/Horse.jpeg")

# Resize images to same size
img2 = cv2.resize(img2, (img1.shape[1], img1.shape[0]))

# --------------------------------
# Arithmetic Operations
# --------------------------------

# Addition
add = cv2.add(img1, img2)

# Subtraction
sub = cv2.subtract(img1, img2)

# Multiplication
mul = cv2.multiply(img1, img2)

# Division
div = cv2.divide(img1, img2)

# --------------------------------
# Logical Operations
# --------------------------------

# Convert to binary images
gray1 = cv2.cvtColor(img1, cv2.COLOR_BGR2GRAY)
gray2 = cv2.cvtColor(img2, cv2.COLOR_BGR2GRAY)

_, bin1 = cv2.threshold(gray1, 127, 255, cv2.THRESH_BINARY)
_, bin2 = cv2.threshold(gray2, 127, 255, cv2.THRESH_BINARY)

# NOT
not_img = cv2.bitwise_not(bin1)

# AND
and_img = cv2.bitwise_and(bin1, bin2)

# OR
or_img = cv2.bitwise_or(bin1, bin2)

# XOR
xor_img = cv2.bitwise_xor(bin1, bin2)

# NAND
nand_img = cv2.bitwise_not(cv2.bitwise_and(bin1, bin2))

# NOR
nor_img = cv2.bitwise_not(cv2.bitwise_or(bin1, bin2))

# EXNOR (XNOR)
exnor_img = cv2.bitwise_not(cv2.bitwise_xor(bin1, bin2))

# --------------------------------
# Display Results
# --------------------------------

cv2.imshow("Addition", add)
cv2.imshow("Subtraction", sub)
cv2.imshow("Multiplication", mul)
cv2.imshow("Division", div)

cv2.imshow("NOT", not_img)
cv2.imshow("AND", and_img)
cv2.imshow("OR", or_img)
cv2.imshow("XOR", xor_img)
cv2.imshow("NAND", nand_img)
cv2.imshow("NOR", nor_img)
cv2.imshow("EXNOR", exnor_img)

cv2.waitKey(0)
cv2.destroyAllWindows()