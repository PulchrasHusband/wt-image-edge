# wt-image-edge
From an image generates a War Thunder sight file using edge detection.

Uses openCV and Numpy. Written in Python. Run wtimage.py in the same folder as template.blk and your image. Output should be called sight_output.blk while the preview should be in line_img.png. Drag sight_output.blk to C:\Users\<"user name">\Documents\My Games\WarThunder\Saves\<"user ID">\production\UserSights\all_tanks and make the necessary folders (UserSights and all_tanks may not be there).

Basically runs Canny edge detection and then uses probabilistic Hough Line Transform to generate the lines.

:3
