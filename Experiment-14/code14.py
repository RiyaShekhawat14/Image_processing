import cv2
import numpy as np
from matplotlib import pyplot as plt

# Read image
img = cv2.imread("Experiment-14/sunflower.jpeg", 0)

# -----------------------------
# Apply DFT
# -----------------------------
dft = cv2.dft(np.float32(img), flags=cv2.DFT_COMPLEX_OUTPUT)
dft_shift = np.fft.fftshift(dft)

# Magnitude Spectrum
magnitude_spectrum = 20 * np.log(cv2.magnitude(dft_shift[:,:,0], dft_shift[:,:,1]))

# -----------------------------
# Low Pass Filter
# -----------------------------
rows, cols = img.shape
crow, ccol = rows//2 , cols//2

mask_low = np.zeros((rows, cols, 2), np.uint8)
mask_low[crow-30:crow+30, ccol-30:ccol+30] = 1

low_pass = dft_shift * mask_low
low_ishift = np.fft.ifftshift(low_pass)
img_low = cv2.idft(low_ishift)
img_low = cv2.magnitude(img_low[:,:,0], img_low[:,:,1])

# -----------------------------
# High Pass Filter
# -----------------------------
mask_high = np.ones((rows, cols, 2), np.uint8)
mask_high[crow-30:crow+30, ccol-30:ccol+30] = 0

high_pass = dft_shift * mask_high
high_ishift = np.fft.ifftshift(high_pass)
img_high = cv2.idft(high_ishift)
img_high = cv2.magnitude(img_high[:,:,0], img_high[:,:,1])

# -----------------------------
# Display
# -----------------------------
plt.subplot(231), plt.imshow(img, cmap='gray'), plt.title('Original')
plt.subplot(232), plt.imshow(magnitude_spectrum, cmap='gray'), plt.title('DFT')
plt.subplot(233), plt.imshow(img_low, cmap='gray'), plt.title('Low Pass')
plt.subplot(234), plt.imshow(img_high, cmap='gray'), plt.title('High Pass')

plt.show()