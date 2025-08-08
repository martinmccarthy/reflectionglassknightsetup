import cv2
from deepface import DeepFace # https://research.facebook.com/publications/deepface-closing-the-gap-to-human-level-performance-in-face-verification/

face_cascade = cv2.CascadeClassifier("haarcascade_frontalface_default.xml")
cap = cv2.VideoCapture(0)

while True:
    ret, frame = cap.read()
    if not ret:
        break

    grayscale = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
    faces = face_cascade.detectMultiScale(grayscale, 1.1, 5)

    for(x, y, width, height) in faces:
        roi = frame[y:y+height, x:x+width]

        try:
            analysis = DeepFace.analyze(roi, actions=["emotion"], enforce_detection=False)
            emotion = analysis[0]['dominant_emotion']
        except:
            emotion = "n/a"

        cv2.rectangle(frame, (x,y), (x + width, y + height), (0,255,255))
        cv2.putText(frame, emotion, (x, y - 10), cv2.FONT_HERSHEY_SIMPLEX, 0.9, (0,255,255), 2)


    cv2.imshow("faces", frame)

    cv2.imshow("Detected Faces", frame)

    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()