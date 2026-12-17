
import cv2
import pandas as pd
import math

colors = pd.read_csv("colors.csv")

image = cv2.imread("image.jpg")

if image is None:
    print("Error: image.jpg not found!")
    exit()

display_image = image.copy()


def get_color_name(R, G, B):
    minimum = float("inf")
    color_name = "Unknown"

    for i in range(len(colors)):
        r = int(colors.loc[i, "red"])
        g = int(colors.loc[i, "green"])
        b = int(colors.loc[i, "blue"])

        distance = math.sqrt(
            (R-r)**2 + (G-g)**2 + (B-b)**2
        )

        if distance < minimum:
            minimum = distance
            color_name = colors.loc[i, "color_name"]

    return color_name


def click_event(event, x, y, flags, param):
    global display_image

    if event == cv2.EVENT_LBUTTONDOWN:
        b, g, r = image[y, x]

        R, G, B = int(r), int(g), int(b)

        color_name = get_color_name(R, G, B)

        print("Detected Color:", color_name)
        print("RGB Values:", R, G, B)

        display_image = image.copy()

        cv2.rectangle(
            display_image,
            (20, 110),
            (120, 180),
            (B, G, R),
            -1
        )

        cv2.putText(
            display_image,
            color_name,
            (20, 50),
            cv2.FONT_HERSHEY_SIMPLEX,
            1,
            (0, 0, 0),
            2
        )

        cv2.putText(
            display_image,
            f"RGB: {R}, {G}, {B}",
            (20, 90),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.7,
            (0, 0, 0),
            2
        )

        cv2.imshow("Color Detection", display_image)


cv2.imshow("Color Detection", display_image)

cv2.setMouseCallback("Color Detection", click_event)

print("Click any color in your image.")
print("Press ESC to exit.")

while True:
    key = cv2.waitKey(1) & 0xFF

    if key == 27:
        break

cv2.destroyAllWindows()
