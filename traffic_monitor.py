import cv2
# (Load the video capture device)
cap = cv2.VideoCapture('traffic_video.mp4') #You can add live capture feed of camera module using Android API:- https://shorturl.at/fMBjd
def process_frame(frame):
    # Convert the frame to grayscale
    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)

    # Apply thresholding to segment out the vehicles
    _, thresh = cv2.threshold(gray, 0, 255, cv2.THRESH_BINARY_INV + cv2.THRESH_OTSU)

    # Find contours of the vehicles
    contours, _ = cv2.findContours(thresh, cv2.RETR_TREE, cv2.CHAIN_APPROX_SIMPLE)

    # Iterate through the contours and count the number of vehicles
    vehicle_count = 0
    for contour in contours:
        area = cv2.contourArea(contour)
        if area > 100:
            vehicle_count += 1
    return vehicle_count

def test_process_frame_empty():
    import numpy as np
    dummy_frame = np.zeros((100, 100, 3), dtype=np.uint8)
    count = process_frame(dummy_frame)
    assert count >= 0

while True:
    try:
        ret, frame = cap.read()
        if not ret:
            break

        vehicle_count = process_frame(frame)
        print(f'Vehicle count: {vehicle_count}')
    except Exception as e:
        print(f'Error occurred: {e}')
        break