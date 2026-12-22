# Load Python's maths tools
import math

# Measure the straight-line distance between two points
def distance(a, b):
    return math.hypot(a.x - b.x, a.y - b.y)

# Take one hand and return the names of the fingers that are up
def fingers_up(hand):
    # Start with an empty list
    up = []

    # Thumb: up if its tip (4) is further from the little finger's
    # base (17) than its own joint (3) is
    if distance(hand[4], hand[17]) > distance(hand[3], hand[17]):
        up.append("thumb")

    # Other fingers: name, tip number, middle joint number
    fingers = [("index", 8, 6), ("middle", 12, 10), ("ring", 16, 14), ("little", 20, 18)]

    # Check each finger: is the tip further from the wrist (0) than the joint?
    for name, tip, joint in fingers:
        if distance(hand[tip], hand[0]) > distance(hand[joint], hand[0]):
            up.append(name)

    # Hand the finished list back
    return up

# Take the list of raised fingers and return the gesture's name
# Take the list of raised fingers and return the matching emoji
def gesture_name(up):
    # Only the thumb is up
    if up == ["thumb"]:
        return "👍"

    # Index and middle are up
    if up == ["index", "middle"]:
        return "✌️"

    # Only the middle finger is up
    if up == ["middle"]:
        return "🖕"

    # Only the index finger is up
    if up == ["index"]:
        return "☝️"

    # All five are up
    if up == ["thumb", "index", "middle", "ring", "little"]:
        return "✋"

    # No fingers are up
    if up == []:
        return "✊"

    # Nothing matched, so return empty text
    return ""

