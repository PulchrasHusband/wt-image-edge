import cv2
import numpy as np

OUTPUT_IMAGE_PATH = "line_img.png"
OUTPUT_FILE_PATH = "sight_output.blk"

print("Enter relative path: ")
path = input()
image = cv2.imread(path)
blank_image2 = 255 * np.ones(image.shape, dtype=np.uint8)

#edging it
gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
canny = cv2.Canny(cv2.erode(gray, cv2.getStructuringElement(cv2.MORPH_RECT, (3, 3))), 40, 80)

h, w, c = image.shape
SHIFT = 0
SCALEFACTOR = 0.45
h = h / SCALEFACTOR

#making it vertices and shit
lines_list =[]
lines = cv2.HoughLinesP(canny, 1, np.pi/180, threshold=8, minLineLength=0,maxLineGap=1)
for points in lines:
    x1,y1,x2,y2=points[0]
    cv2.line(blank_image2,(x1,y1),(x2,y2),(0,255,0),1)
    lines_list.append([(x1,y1),(x2,y2)])
    SHIFT = y1 if y1 > SHIFT else SHIFT
    SHIFT = y2 if y2 > SHIFT else SHIFT

cv2.imwrite(OUTPUT_IMAGE_PATH, blank_image2)

print("Opened image at path: " + path + ". Output located at " + OUTPUT_FILE_PATH + ". Output image located at " + OUTPUT_IMAGE_PATH + ". Made with love by PulchrasHusband :3")

with open(OUTPUT_FILE_PATH, "w") as f:
    with open("template.blk", "r") as f2:
        f.write(f2.read())
    f.write("\n")
    for l in lines_list:
        # 8/95 is to get out of the way of the range number
        output = "line { line:p4 = " + str(l[0][0]/h + 8/95) + ", " + str(l[0][1]/h - SHIFT/h) + ", "+ str(l[1][0]/h + 8/95) + ", " + str(l[1][1]/h - SHIFT/h) + "; move:b = false; }"
        f.write("   " + output + "\n")
        #print(output)
    f.write("}")
