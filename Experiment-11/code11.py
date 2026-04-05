import cv2
import numpy as np

# Read image
img = cv2.imread("Experiment-11/apples.jpeg", 0)

# -----------------------------
# Add Gaussian Noise
# -----------------------------
row, col = img.shape
mean = 0
sigma = 25
gaussian = np.random.normal(mean, sigma, (row, col))
gaussian_noise = img + gaussian
gaussian_noise = np.clip(gaussian_noise, 0, 255).astype(np.uint8)

# -----------------------------
# Add Salt & Pepper Noise
# -----------------------------
snp = img.copy()
prob = 0.02

# Salt noise
salt = np.random.rand(row, col)
snp[salt < prob] = 255

# Pepper noise
pepper = np.random.rand(row, col)
snp[pepper < prob] = 0

# -----------------------------
# Remove Noise
# -----------------------------
median = cv2.medianBlur(snp, 5)
gaussian_filter = cv2.GaussianBlur(gaussian_noise, (5,5), 0)

# -----------------------------
# Smoothing Filters
# -----------------------------
average = cv2.blur(img, (5,5))
bilateral = cv2.bilateralFilter(img, 9, 75, 75)

# -----------------------------
# Show Images
# -----------------------------
cv2.imshow("Original", img)
cv2.imshow("Gaussian Noise", gaussian_noise)
cv2.imshow("Salt & Pepper Noise", snp)
cv2.imshow("Median Filter", median)
cv2.imshow("Gaussian Filter", gaussian_filter)
cv2.imshow("Averaging Filter", average)
cv2.imshow("Bilateral Filter", bilateral)

cv2.waitKey(0)
cv2.destroyAllWindows()