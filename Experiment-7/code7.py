import cv2

# Read image
img = cv2.imread("Experiment-7/sunflower.jpg")

if img is None:
    print("Image not loaded")
    exit()

# Draw Line
cv2.line(img, (50, 50), (300, 50), (0, 255, 0), 2)

# Draw Rectangle (x1,y1) to (x2,y2)
cv2.rectangle(img, (100, 100), (300, 250), (255, 0, 0), 2)

# Draw Circle (center, radius)
cv2.circle(img, (400, 200), 50, (0, 0, 255), 2)

# Put Text (Write your name)
cv2.putText(img, "Riya Shekhawat", (50, 400),
            cv2.FONT_HERSHEY_SIMPLEX,
            1, (255, 255, 0), 2)

# Show image
cv2.imshow("Annotated Image", img)
cv2.waitKey(0)
cv2.destroyAllWindows()