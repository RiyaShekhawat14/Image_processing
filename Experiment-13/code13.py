import cv2

# Read image in grayscale
img = cv2.imread("Experiment-13/grayscale.jpeg", 0)

# -------------------------
# 1. Simple Threshold
# -------------------------
_, simple_thresh = cv2.threshold(img, 127, 255, cv2.THRESH_BINARY)

# -------------------------
# 2. Adaptive Threshold
# -------------------------
adaptive_thresh = cv2.adaptiveThreshold(
    img, 255,
    cv2.ADAPTIVE_THRESH_MEAN_C,
    cv2.THRESH_BINARY,
    11, 2)

# -------------------------
# 3. Otsu Threshold
# -------------------------
_, otsu_thresh = cv2.threshold(
    img, 0, 255,
    cv2.THRESH_BINARY + cv2.THRESH_OTSU)

# -------------------------
# Show Images
# -------------------------
cv2.imshow("Original", img)
cv2.imshow("Simple Threshold", simple_thresh)
cv2.imshow("Adaptive Threshold", adaptive_thresh)
cv2.imshow("Otsu Threshold", otsu_thresh)

cv2.waitKey(0)
cv2.destroyAllWindows()