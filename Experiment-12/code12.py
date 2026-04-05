import cv2
import numpy as np

# Read image in grayscale
img = cv2.imread("Experiment-12/sunflower.jpeg", 0)

# -----------------------------
# Prewitt Operator (Manual Kernel)
# -----------------------------
kernelx = np.array([[1, 0, -1],
                    [1, 0, -1],
                    [1, 0, -1]])

kernely = np.array([[1, 1, 1],
                    [0, 0, 0],
                    [-1, -1, -1]])

prewitt_x = cv2.filter2D(img, -1, kernelx)
prewitt_y = cv2.filter2D(img, -1, kernely)

prewitt = prewitt_x + prewitt_y

# -----------------------------
# Laplacian Operator
# -----------------------------
laplacian = cv2.Laplacian(img, cv2.CV_64F)
laplacian = np.uint8(np.absolute(laplacian))

# -----------------------------
# Canny Edge Detection
# -----------------------------
canny = cv2.Canny(img, 100, 200)

# -----------------------------
# Show Images
# -----------------------------
cv2.imshow("Original", img)
cv2.imshow("Prewitt Edge", prewitt)
cv2.imshow("Laplacian Edge", laplacian)
cv2.imshow("Canny Edge", canny)

cv2.waitKey(0)
cv2.destroyAllWindows()