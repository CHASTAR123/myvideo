import cv2
import numpy as np
import os , sys
from PIL import Image

path = 'C:/Users/chara/OneDrive/Documents/Jet Learn/pgzero/img'
os.chdir(path)

W, H = (0, 0)
total_images = len(os.listdir('.'))

for i in os.listdir('.'):
    if i.endswith('.jpg') or i.endswith('.png') or i.endswith('.jpeg') or i.endswith('.webp'):
        img = Image.open(os.path.join(path, i))
        w, h = img.size
        W += w
        H += h
W = W//total_images
H = H//total_images

for i in os.listdir('.'):
    if i.endswith('.jpg') or i.endswith('.png') or i.endswith('.jpeg') or i.endswith('.webp'):
        img = Image.open(os.path.join(path, i))
        image_resize = img.resize((W, H),Image.LANCZOS)
        image_resize.save(i, 'PNG', quality = 95)

def video_generator():
    myvideo = 'myvid.avi'
    images = []
    for i in os.listdir('.'):
        if i.endswith('.jpg') or i.endswith('.png') or i.endswith('.jpeg') or i.endswith('.webp'):
            images.append(i)
    video = cv2.VideoWriter(myvideo, 0,1, (w, h))
    for i in images:
        video.write(cv2.imread(os.path.join('.', i)))
    cv2.destroyAllWindows()
    video.release()
video_generator()
