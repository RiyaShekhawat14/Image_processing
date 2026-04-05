import cv2
import numpy as np
from matplotlib import pyplot as plt

# Read images
over = cv2.imread("Experiment-8/overexposed.jpeg", 0)
under = cv2.imread("Experiment-8/underexposed.jpeg", 0)

# -----------------------------
# Histogram Equalization
# -----------------------------
over_eq = cv2.equalizeHist(over)
under_eq = cv2.equalizeHist(under)

# -----------------------------
# Gamma Correction (Power Law)
# -----------------------------
def gamma_correction(image, gamma):
    return np.array(255*(image/255) ** gamma, dtype='uint8')

# Gamma values
gamma_over = 0.5     # reduce brightness
gamma_under = 2.0    # increase brightness

over_gamma = gamma_correction(over, gamma_over)
under_gamma = gamma_correction(under, gamma_under)

# -----------------------------
# Image Negation
# -----------------------------
over_neg = 255 - over
under_neg = 255 - under

# -----------------------------
# Plot Histograms
# -----------------------------
plt.figure(figsize=(10,5))

plt.subplot(2,2,1)
plt.hist(over.ravel(), 256, [0,256])
plt.title("Overexposed Histogram Before")

plt.subplot(2,2,2)
plt.hist(over_eq.ravel(), 256, [0,256])
plt.title("Overexposed Histogram After")

plt.subplot(2,2,3)
plt.hist(under.ravel(), 256, [0,256])
plt.title("Underexposed Histogram Before")

plt.subplot(2,2,4)
plt.hist(under_eq.ravel(), 256, [0,256])
plt.title("Underexposed Histogram After")

plt.show()

# -----------------------------
# Show Images
# -----------------------------
cv2.imshow("Overexposed", over)
cv2.imshow("Over Equalized", over_eq)
cv2.imshow("Over Gamma", over_gamma)
cv2.imshow("Over Negative", over_neg)

cv2.imshow("Underexposed", under)
cv2.imshow("Under Equalized", under_eq)
cv2.imshow("Under Gamma", under_gamma)
cv2.imshow("Under Negative", under_neg)

cv2.waitKey(0)
cv2.destroyAllWindows()