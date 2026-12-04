
import cv2
from ultralytics import YOLO
from pathlib import Path
from database import save_vehicle

# Load YOLO11 model
model = YOLO("yolo11n.pt")

# Vehicle classes
VEHICLE_CLASSES = [2, 3, 5, 7]

# Store already saved vehicle IDs
saved_vehicle_ids = set()

# Detect vehicle colour
def detect_color(image):

    if image.size == 0:
        return "Unknown"

    height, width = image.shape[:2]

    crop = image[
        height // 4: 3 * height // 4,
        width // 4: 3 * width // 4
    ]

    if crop.size == 0:
        return "Unknown"

    hsv = cv2.cvtColor(crop, cv2.COLOR_BGR2HSV)

    h, s, v = cv2.mean(hsv)[:3]

    if v < 50:
        return "Black"
    elif s < 35 and v > 190:
        return "White"
    elif s < 35:
        return "Gray"
    elif h < 10 or h > 170:
        return "Red"
    elif h < 22:
        return "Orange"
    elif h < 35:
        return "Yellow"
    elif h < 85:
        return "Green"
    elif h < 130:
        return "Blue"
    else:
        return "Purple"

# Vehicle detection and tracking
def detect_vehicles():

    global saved_vehicle_ids

    BASE_DIR = Path(__file__).resolve().parent.parent

    video_path = str(BASE_DIR / "videos" / "traffic.mp4.mp4")

    cap = cv2.VideoCapture(video_path)

    if not cap.isOpened():
        print("Error: Cannot open video!")
        print("Check traffic.mp4.mp4 in videos folder")
        return

    cv2.namedWindow(
        "Real-Time Vehicle Detection",
        cv2.WINDOW_NORMAL
    )

    cv2.resizeWindow(
        "Real-Time Vehicle Detection",
        900,
        550
    )

    print("Vehicle Detection Started...")
    print("Tracking and PostgreSQL saving started...")

    while True:

        ret, frame = cap.read()

        if not ret:
            break

        # YOLO + ByteTrack tracking
        results = model.track(
            frame,
            persist=True,
            tracker="bytetrack.yaml",
            conf=0.35,
            classes=VEHICLE_CLASSES,
            verbose=False
        )

        for result in results:

            if result.boxes is None:
                continue

            if result.boxes.id is None:
                continue

            boxes = result.boxes

            for box, track_id in zip(
                boxes,
                boxes.id.int().tolist()
            ):

                x1, y1, x2, y2 = map(
                    int,
                    box.xyxy[0].tolist()
                )

                class_id = int(box.cls[0])

                vehicle_name = model.names[class_id]

                confidence = float(box.conf[0])

                vehicle_id = int(track_id)

                vehicle_crop = frame[y1:y2, x1:x2]

                color = detect_color(vehicle_crop)

                label = (
                    f"ID: {vehicle_id} | "
                    f"{vehicle_name} | {color}"
                )

                # Save only once per tracking ID
                if vehicle_id not in saved_vehicle_ids:

                    success = save_vehicle(
                        vehicle_id,
                        vehicle_name,
                        color,
                        confidence
                    )

                    if success:
                        saved_vehicle_ids.add(vehicle_id)

                        print(
                            "Saved:",
                            vehicle_id,
                            vehicle_name,
                            color
                        )

                # Draw bounding box
                cv2.rectangle(
                    frame,
                    (x1, y1),
                    (x2, y2),
                    (0, 255, 0),
                    2
                )

                # Display ID, type and colour
                cv2.putText(
                    frame,
                    label,
                    (x1, max(y1 - 10, 20)),
                    cv2.FONT_HERSHEY_SIMPLEX,
                    0.6,
                    (0, 255, 0),
                    2
                )

        # Resize display only
        screen_width = 900
        screen_height = 550

        h, w = frame.shape[:2]

        scale = min(
            screen_width / w,
            screen_height / h
        )

        new_width = int(w * scale)
        new_height = int(h * scale)

        display_frame = cv2.resize(
            frame,
            (new_width, new_height)
        )

        cv2.imshow(
            "Real-Time Vehicle Detection",
            display_frame
        )

        # Press Q to stop
        if cv2.waitKey(1) & 0xFF == ord("q"):
            break

    cap.release()
    cv2.destroyAllWindows()

    print("Vehicle Detection Completed!")
    print("Total unique IDs saved:", len(saved_vehicle_ids))

if __name__ == "__main__":
    detect_vehicles()