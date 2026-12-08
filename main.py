import time
import vlc

# REPLACE VIDEO PATH AFTER 'r' LETTER
VIDEO_PATH = r"C:\Users\admin\Downloads\2026-12-08-185236185.mp4"

instance = vlc.Instance()
player = instance.media_player_new()
media = instance.media_new(VIDEO_PATH)
player.set_media(media)

player.set_fullscreen(True)
player.play()

time.sleep(0.5)

while player.get_state() not in [
    vlc.State.Ended,
    vlc.State.Stopped,
    vlc.State.Error,
]:
    time.sleep(0.2)

player.stop()
player.release()
