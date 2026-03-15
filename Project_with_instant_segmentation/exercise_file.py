from ultralytics import YOLO
import cv2

# --- Инициализация ---
model = YOLO("yolo11n-seg.pt")

# Променлива за Задача 3
unique_ids = set()

# Стартиране на проследяването
results = model.track(source="0", show=True, persist=True, stream=True)

for r in results:
    if r.boxes.id is not None:
        # Вземане на броя обекти и техните ID-та
        count = len(r.boxes)
        track_ids = r.boxes.id.int().tolist()

        # --- TODO: ЗАДАЧА 1 ---
        # Напишете код, който принтира "ALARM", ако в кадъра има повече от 2 обекта.
        # Hint: Използвайте променливата 'count'.
        
        
        # --- TODO: ЗАДАЧА 2 ---
        # Направете така, че моделът да следи САМО мобилни телефони.
        # Hint: Трябва да добавите аргумента 'classes=[67]' в model.track() по-горе.
        
        
        # --- TODO: ЗАДАЧА 3 ---
        # Добавете всички засечени ID-та в множеството 'unique_ids', за да преброите 
        # колко ОБЩО различни обекта са минали пред камерата.
        # Hint: Използвайте unique_ids.update(track_ids)
        
        
        # Печат на текущата статистика
        print(f"Current: {count} | Total Unique: {len(unique_ids)}")

    # Прекратяване при натискане на 'q'
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

# --- TODO: ЗАДАЧА 4 ---
# Изпишете финално съобщение при изход и затворете прозорците.
# Hint: Използвайте cv2.destroyAllWindows()