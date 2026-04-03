import cv2

##load the image
img=cv2.imread("Experiment-2/sunflower.jpeg")

##height width of image shape
h,w=img.shape[:2]

##resize the image without respect ratio
resize1=cv2.resize(img,(300,300))

###resize the image with respect ratio
scale=0.5
new_w=int(w*scale)
new_h=int(h*scale)
resize2=cv2.resize(img,(new_w,new_h))

##crop square from centre 
square_size = min(h, w) // 8

center_x = w // 2
center_y = h // 2

x1 = center_x - square_size // 2
x2 = center_x + square_size // 2
y1 = center_y - square_size // 2
y2 = center_y + square_size // 2

crop = img[y1:y2, x1:x2]

# Display images

cv2.imshow("Original", img)
cv2.imshow("Resize Without Aspect Ratio", resize1)
cv2.imshow("Resize With Aspect Ratio", resize2)
cv2.imshow("Cropped Center Square", crop)

cv2.waitKey(0)
cv2.destroyAllWindows()