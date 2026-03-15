from ultralytics import YOLO
import cv2

model = YOLO("yolo11n-seg.pt")

unique_ids = set()

results = model.track(
    source="0", 
    show=True, 
    persist=True, 
    stream=True, 
    classes=[67]
)

for r in results:
    if r.boxes.id is not None:
        count = len(r.boxes)
        track_ids = r.boxes.id.int().tolist()

        if count > 2:
            print("ALARM")
        
        unique_ids.update(track_ids)
        
        print(f"Current: {count} | Total Unique: {len(unique_ids)}")

    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

print("You've successfully quit the program!")
cv2.destroyAllWindows()