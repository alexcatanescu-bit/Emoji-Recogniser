# Load OpenCV and MediaPipe
import cv2
import mediapipe as mp
# Load the function you just wrote
# Load both of your functions
from rules import fingers_up, gesture_name   
from draw import draw_emoji  

# Load the hand finder (same as before)
settings = mp.tasks.vision.HandLandmarkerOptions(
    base_options=mp.tasks.BaseOptions(model_asset_path="hand_landmarker.task")
)
hand_finder = mp.tasks.vision.HandLandmarker.create_from_options(settings)

# Connect to the camera
camera = cv2.VideoCapture(0)

while True:
    # Take a photo, and stop if it failed
    ok, frame = camera.read()
    if not ok:
        print("Couldn't read from the camera")
        break

    # Mirror it
    frame = cv2.flip(frame, 1)

    # --- NEW PART STARTS ---

    # OpenCV stores colours as blue-green-red, MediaPipe wants red-green-blue
    rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)

    # Wrap the photo in the format MediaPipe expects
    photo = mp.Image(image_format=mp.ImageFormat.SRGB, data=rgb)

    # Look for a hand
    result = hand_finder.detect(photo)

    # Get the photo's height and width in pixels
    height, width = frame.shape[:2]

    # Go through each hand found, then each of its 21 points
    for hand in result.hand_landmarks:
        for point in hand:
            # Points come as fractions from 0 to 1, so turn them into pixels
            x = int(point.x * width)
            y = int(point.y * height)

            # Draw a filled green dot, 6 pixels in radius
            cv2.circle(frame, (x, y), 6, (0, 255, 0), -1)

                    # Find which fingers are up, and write their names on the photo
                # Find the raised fingers, then turn them into a gesture name
                # Show the actual list in the terminal
                # Find the raised fingers and turn them into an emoji
        names = gesture_name(fingers_up(hand))

        # Draw the emoji on the photo, and keep the new photo
        frame = draw_emoji(frame, names)
    # --- NEW PART ENDS ---

    # Show it, and stop if Q is pressed
    cv2.imshow("Hand points", frame)
    if cv2.waitKey(1) == ord("q"):
        break

# Turn the camera off and close the window
camera.release()
cv2.destroyAllWindows()