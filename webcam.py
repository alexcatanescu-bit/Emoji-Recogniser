# Load OpenCV
import cv2

# Connect to the first camera
camera = cv2.VideoCapture(0)

# Repeat everything indented below until something says "break"
while True:
    # Take one picture
    ok, frame = camera.read()

    # If no picture came back, say so and leave the loop
    if not ok:
        print("Couldn't read from the camera")
        break

    # Mirror the picture left to right, so it feels like a mirror
    frame = cv2.flip(frame, 1)

    # Show the picture in a window called "Webcam"
    cv2.imshow("Webcam", frame)

    # Wait 1 millisecond for a key press. If it was Q, leave the loop
    if cv2.waitKey(1) == ord("q"):
        break

# Disconnect from the camera
camera.release()

# Close the window
cv2.destroyAllWindows()