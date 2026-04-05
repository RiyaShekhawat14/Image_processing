import cv2

# Read image
img = cv2.imread("Experiment-6/sunflower.jpeg")

if img is None:
    print("Image not loaded")
    exit()

img_copy = img.copy()

# Select center pixel
x = img.shape[0] // 2
y = img.shape[1] // 2

print("Selected Pixel:", x, y)

# 4 neighbors
neighbors_4 = [(x-1,y),(x+1,y),(x,y-1),(x,y+1)]

# Diagonal neighbors
neighbors_diag = [(x-1,y-1),(x-1,y+1),(x+1,y-1),(x+1,y+1)]

# 8 neighbors
neighbors_8 = neighbors_4 + neighbors_diag

# Print pixel values
print("\n4 Neighbors:")
for nx, ny in neighbors_4:
    if 0 <= nx < img.shape[0] and 0 <= ny < img.shape[1]:
        print(img[nx, ny])

print("\nDiagonal Neighbors:")
for nx, ny in neighbors_diag:
    if 0 <= nx < img.shape[0] and 0 <= ny < img.shape[1]:
        print(img[nx, ny])

print("\n8 Neighbors:")
for nx, ny in neighbors_8:
    if 0 <= nx < img.shape[0] and 0 <= ny < img.shape[1]:
        print(img[nx, ny])

# Change neighbors to black
for nx, ny in neighbors_8:
    if 0 <= nx < img.shape[0] and 0 <= ny < img.shape[1]:
        img_copy[nx, ny] = [0,0,0]

# Show images
cv2.imshow("Original Image", img)
cv2.imshow("Modified Image", img_copy)

cv2.waitKey(0)
cv2.destroyAllWindows()