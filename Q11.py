class AudioFile:
    def play(self):
        print("Playing audio track...")


class VideoFile:
    def play(self):
        print("Rendering video stream...")


def play_media(media_object):
    media_object.play()


files = [AudioFile(), VideoFile()]

for f in files:
    play_media(f)