import pygame
import subprocess
import time

# Define video paths
videos = [
    "/home/pi/Desktop/AUDIO-HIKIKOMORI/AD.mp4",
    "/home/pi/Desktop/AUDIO-HIKIKOMORI/WC.mp4",
    "/home/pi/Desktop/AUDIO-HIKIKOMORI/SY.mp4"
]

current = 0
player = None
paused = False

# Set up Pygame for key handling
pygame.init()
screen = pygame.display.set_mode((640, 480))
pygame.display.set_caption("Video Controller")

def play_video(index):
    global player
    stop_video()
    player = subprocess.Popen([
        "mpv", "--loop", "--fullscreen", "--no-osd", "--really-quiet", videos[index]
    ])

def stop_video():
    global player
    if player:
        player.terminate()
        player.wait()
        time.sleep(0.2)

def toggle_pause():
    global player, paused
    if player:
        player.stdin.write(b"pause\n")
        player.stdin.flush()
        paused = not paused

play_video(current)

running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        elif event.type == pygame.KEYDOWN:
            if event.key == pygame.K_RIGHT:
                current = (current + 1) % len(videos)
                play_video(current)

            elif event.key == pygame.K_LEFT:
                current = (current - 1) % len(videos)
                play_video(current)

            elif event.key == pygame.K_DOWN:
                # mpv doesn't accept stdin pause from subprocess by default unless using IPC
                # So instead of pausing via stdin, re-launching with `pause` is a workaround
                stop_video()
                if not paused:
                    player = subprocess.Popen([
                        "mpv", "--pause", "--loop", "--fullscreen", "--no-osd", "--really-quiet", videos[current]
                    ])
                    paused = True
                else:
                    player = subprocess.Popen([
                        "mpv", "--loop", "--fullscreen", "--no-osd", "--really-quiet", videos[current]
                    ])
                    paused = False

    time.sleep(0.1)

stop_video()
pygame.quit()
