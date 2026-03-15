from ultralytics import YOLO
import cv2
import winsound  


model = YOLO("yolo11n-seg.pt") 
results = model.track(
    source="0", 
    show=True,      
    persist=True,   
    conf=0.5,
    stream=True     
)

print("System active. Press 'q' in the camera window to exit.")

for r in results:
    if r.boxes.id is not None:
        count = len(r.boxes)
        h_img, w_img = r.orig_img.shape[:2]
        total_area = h_img * w_img

        for box in r.boxes.xywh:  
            obj_w = box[2]
            obj_h = box[3]
            obj_area = obj_w * obj_h
            
            
            coverage_percent = (obj_area / total_area) * 100
            if coverage_percent > 25:
                print(f"WARNING: Object too close! ({coverage_percent:.1f}%)")
                winsound.Beep(1000, 200)

        print(f"Monitoring: {count} objects tracked.")
    

    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

print("You've successfully quit the program!")
cv2.destroyAllWindows()