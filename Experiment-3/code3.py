import cv2
import numpy as np

# Create blank white image
img1 = np.ones((200, 300, 3), dtype="uint8") * 255


# Image 1: Black background with white rectangle

img_black = np.zeros((200, 300, 3), dtype="uint8")
cv2.rectangle(img_black, (110, 80), (190, 120), (255, 255, 255), -1)


# Image 2: White image with small black squares at corners

img_corners = np.ones((200, 300, 3), dtype="uint8") * 255
cv2.rectangle(img_corners, (0, 0), (20, 20), (0, 0, 0), -1)
cv2.rectangle(img_corners, (280, 0), (300, 20), (0, 0, 0), -1)
cv2.rectangle(img_corners, (0, 180), (20, 200), (0, 0, 0), -1)
cv2.rectangle(img_corners, (280, 180), (300, 200), (0, 0, 0), -1)


# Image 3: Grid

img_grid = np.ones((200, 300, 3), dtype="uint8") * 255

for x in range(0, 300, 40):
    cv2.line(img_grid, (x, 0), (x, 200), (0, 0, 0), 2)

for y in range(0, 200, 40):
    cv2.line(img_grid, (0, y), (300, y), (0, 0, 0), 2)


# Image 4: Colored squares

img_color = np.ones((200, 300, 3), dtype="uint8") * 255
cv2.rectangle(img_color, (0, 0), (30, 30), (0, 0, 0), -1)       # black
cv2.rectangle(img_color, (270, 0), (300, 30), (255, 0, 0), -1)  # blue
cv2.rectangle(img_color, (0, 170), (30, 200), (0, 255, 0), -1)  # green
cv2.rectangle(img_color, (270, 170), (300, 200), (0, 0, 255), -1) # red


# Show all images

cv2.imshow("Black Rectangle", img_black)
cv2.imshow("Corner Squares", img_corners)
cv2.imshow("Grid", img_grid)
cv2.imshow("Colored Corners", img_color)

cv2.waitKey(0)
cv2.destroyAllWindows()