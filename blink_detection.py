import cv2
import mediapipe as mp
import pygame
import time

# Initialize pygame mixer
pygame.mixer.init()

# Initialize MediaPipe Face Mesh
mp_face_mesh = mp.solutions.face_mesh

face_mesh = mp_face_mesh.FaceMesh(
    static_image_mode=False,
    max_num_faces=1,
    refine_landmarks=True,
    min_detection_confidence=0.5,
    min_tracking_confidence=0.5
)

# Open webcam
cap = cv2.VideoCapture(0)

blink_count = 0
eyes_closed = False

closed_start = None
alarm_playing = False

while True:

    success, frame = cap.read()

    if not success:
        break

    frame = cv2.flip(frame, 1)

    rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)

    results = face_mesh.process(rgb)

    if results.multi_face_landmarks:

        for face_landmarks in results.multi_face_landmarks:

            top = face_landmarks.landmark[159]
            bottom = face_landmarks.landmark[145]

            eye_distance = abs(top.y - bottom.y)

            # Blink Detection
            if eye_distance < 0.015:

                if not eyes_closed:
                    eyes_closed = True

                # Drowsiness Detection
                if closed_start is None:
                    closed_start = time.time()

                closed_time = time.time() - closed_start

                if closed_time > 2:

                    cv2.putText(
                        frame,
                        "DROWSINESS ALERT!",
                        (20, 80),
                        cv2.FONT_HERSHEY_SIMPLEX,
                        1,
                        (0, 0, 255),
                        2
                    )

                    if not alarm_playing:
                        pygame.mixer.music.load("alarm.wav")
                        pygame.mixer.music.play()
                        alarm_playing = True

            else:

                if eyes_closed:
                    blink_count += 1

                eyes_closed = False
                closed_start = None
                alarm_playing = False

    cv2.putText(
        frame,
        f"Blinks: {blink_count}",
        (20, 40),
        cv2.FONT_HERSHEY_SIMPLEX,
        1,
        (0, 255, 0),
        2
    )

    cv2.imshow("Driver Monitoring System", frame)

    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
face_mesh.close()
cv2.destroyAllWindows()
