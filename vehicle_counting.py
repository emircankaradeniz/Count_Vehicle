import cv2
from vehicle_detector import VehicleDetector

vd=VehicleDetector()
img = cv2.imread("Vehicles/yon4_20250616_155533.jpg")

vehicle_boxes=vd.detect_vehicles(img)
vehicle_count=len(vehicle_boxes)
for box in vehicle_boxes:
    x,y,w,h=box

    cv2.rectangle(img,(x,y),(x+w,y+h),(25,0,180),3)
    cv2.putText(img,"Vehicles: "+str(vehicle_count),(20,30),0,1,(100,200,0),2)


cv2.imshow("Cars",img)
cv2.waitKey(0)