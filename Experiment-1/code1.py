import cv2 

##Load the image 
img =cv2.imread('Experiment-1/sunflower.jpeg')

##Display the image
cv2.imshow("Sunflower", img)
cv2.waitKey(0)
cv2.destroyAllWindows()

###save the image
cv2.imwrite('sunflower_copy.jpg', img)

###shape of image
print("Shape of image:", img.shape)


#Type of image
print("Type of image:", img.dtype)