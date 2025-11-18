import subprocess
from moviepy import *
from random import randrange
import random
import os
import time
import pygame

link = 'https://www.youtube.com/watch?v=F2YpXC1itEE'

subprocess.call('yt-dlp -f best --download-sections "*%s-%s" --force-keyframes-at-cuts %s -o "%s"' % (0, 55, link, 'output.mp4'))

clip = VideoFileClip('output.mp4')

for frame in range(55):
    clip.save_frame(f"output{frame}.jpg", frame)

clip.close()