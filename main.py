import cv2
from deepface import DeepFace

from kivy.app import App
from kivy.lang import Builder
from kivy.uix.screenmanager import ScreenManager, Screen
from kivy.uix.image import Image
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.behaviors import ButtonBehavior
from kivy.clock import Clock
from kivy.graphics.texture import Texture
from kivy.properties import StringProperty, ObjectProperty, NumericProperty
from kivy.core.window import Window
from kivy.factory import Factory


# --------------------------------------------------
# LOGIN SCREEN
# --------------------------------------------------

class LoginScreen(Screen):
    pass


# --------------------------------------------------
# EMOTION DETECTION SCREEN
# --------------------------------------------------

# --------------------------------------------------
# EMOTION DETECTION SCREEN (MODIFIED FOR FACE BOX)
# --------------------------------------------------

class EmotionScreen(Screen):

    emotion = "Neutral"
    user_name = "User"
    is_detecting = False

    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.capture = None
        self.analysis_interval = 1.0
        self.analyze_event = None
        self.update_frame_event = None
        self._last_frame = None
        
        # New variable to store face coordinates: (x, y, w, h)
        self._face_box = None 

    def on_enter(self, *args):
        self.ids.status_label.text = "Press 'Start Detection' to begin."
        self.ids.music_label.text = "Suggested: N/A"
        self.ids.detection_button.text = "Start Detection"
        self._face_box = None # Clear box on screen entry

    def on_leave(self, *args):
        self.stop_detection()
        self._face_box = None

    def set_username(self, name):
        self.user_name = name
        self.ids.username_label.text = f"Hi, {self.user_name}!"

    def toggle_detection_mode(self):
        if self.ids.detection_button.text == "Go to Playlist":
            self.go_to_playlist(self.emotion)

        elif self.is_detecting:
            self.stop_detection()
            self.ids.detection_button.text = "Start Detection"
            self.ids.status_label.text = "Detection stopped."
            self.ids.music_label.text = "Suggested: N/A"
            self._face_box = None # Clear box on stop

        else:
            self.start_detection()
            self.ids.detection_button.text = "Stop Detection"

    def start_detection(self):
        self.capture = cv2.VideoCapture(0)
        if not self.capture.isOpened():
            self.ids.status_label.text = "Camera error"
            return

        self.is_detecting = True
        self.ids.status_label.text = "Detecting emotion..."
        self.update_frame_event = Clock.schedule_interval(self.update_frame, 1 / 30)
        self.analyze_event = Clock.schedule_interval(self.analyze_emotion, self.analysis_interval)

    def stop_detection(self):
        if self.capture:
            self.capture.release()
            self.capture = None

        if self.update_frame_event:
            self.update_frame_event.cancel()
        if self.analyze_event:
            self.analyze_event.cancel()

        self.is_detecting = False
        self._face_box = None


    # --- MODIFIED: Draws the green box ---
    def update_frame(self, dt):
        if not self.capture or not self.is_detecting:
            return

        ret, frame = self.capture.read()
        if not ret:
            return

        current_frame = frame
        
        # 1. Draw Bounding Box if coordinates exist
        if self._face_box:
            x, y, w, h = self._face_box
            # Define green color in BGR format (OpenCV uses BGR)
            GREEN = (0, 255, 0) 
            # Draw the rectangle on the frame
            cv2.rectangle(
                current_frame, 
                (x, y), 
                (x + w, y + h), 
                GREEN, 
                2 # Thickness of the line
            )

        self._last_frame = current_frame
        buf = cv2.flip(current_frame, 0).tobytes()

        texture = Texture.create(
            size=(current_frame.shape[1], current_frame.shape[0]),
            colorfmt='bgr'
        )
        texture.blit_buffer(buf, colorfmt='bgr', bufferfmt='ubyte')
        self.ids.camera_feed.texture = texture

    # --- MODIFIED: Extracts face coordinates ---
    def analyze_emotion(self, dt):
        if self._last_frame is None:
            return

        try:
            result = DeepFace.analyze(
                self._last_frame,
                actions=['emotion'],
                enforce_detection=False,
                silent=True
            )

            detected = result[0]['dominant_emotion'].capitalize()
            self.emotion = detected
            
            # VITAL: Extract bounding box coordinates (x, y, w, h)
            self._face_box = result[0]['region']['x'], result[0]['region']['y'], result[0]['region']['w'], result[0]['region']['h']

            self.ids.status_label.text = f"Detected Mood: {detected}"
            self.ids.music_label.text = f"Suggested: {self.get_song_for_emotion(detected)}"
            self.ids.detection_button.text = "Go to Playlist"

        except Exception:
            self.ids.status_label.text = "No face detected"
            # VITAL: Clear the face box coordinates if detection fails
            self._face_box = None 

    def get_song_for_emotion(self, emotion):
        return {
            "Happy": "Uptempo Pop",
            "Sad": "Acoustic Ballads",
            "Angry": "Calm Jazz",
            "Neutral": "Lo-fi Beats",
            "Surprise": "Funky Mix"
        }.get(emotion, "Ambient")

    def go_to_playlist(self, emotion):
        self.stop_detection()
        playlist = self.manager.get_screen("playlist_screen")
        playlist.current_emotion = emotion
        playlist.playlist_user_name = self.user_name
        self.manager.current = "playlist_screen"


# --------------------------------------------------
# SONG ROW (PLAYLIST ITEM)
# --------------------------------------------------

class SongRow(ButtonBehavior, BoxLayout):
    track_number = StringProperty("")
    title = StringProperty("")
    artist = StringProperty("")


# --------------------------------------------------
# PLAYLIST SCREEN
# --------------------------------------------------

class PlaylistScreen(Screen):

    current_emotion = StringProperty("Happy")
    playlist_user_name = StringProperty("User")

    def on_enter(self, *args):
        self.ids.playlist_title.text = f"{self.current_emotion.lower()} vibes"
        self.ids.emotion_title.text = self.current_emotion

        container = self.ids.song_list_container
        container.clear_widgets()

        for i, song in enumerate(self.get_playlist(), 1):
            row = Factory.SongRow(
                track_number=str(i),
                title=song["title"],
                artist=song["artist"]
            )

            row.bind(
                on_release=lambda _, s=song: self.open_player(s)
            )

            container.add_widget(row)

    def get_playlist(self):
        return [
            {"title": "Happy", "artist": "Pharrell Williams"},
            {"title": "Levitating", "artist": "Dua Lipa"},
            {"title": "Good as Hell", "artist": "Lizzo"}
        ]

    def open_player(self, song):
        player = self.manager.get_screen("music_player_screen")
        player.playlist_user_name = self.playlist_user_name
        player.current_mood = self.current_emotion
        player.load_and_play_new_song(song["title"], song["artist"], self.current_emotion)
        self.manager.current = "music_player_screen"


# --------------------------------------------------
# MUSIC PLAYER SCREEN (ICON-BASED)
# --------------------------------------------------

class MusicPlayerScreen(Screen):

    current_song_title = StringProperty("Song")
    current_song_artist = StringProperty("Artist")
    current_mood = StringProperty("Happy")
    playlist_user_name = StringProperty("User")

    max_song_duration = NumericProperty(240.0)
    current_song_position = NumericProperty(0.0)

    is_playing = False
    update_event = ObjectProperty(None, allownone=True)

    def on_enter(self, *args):
        self.is_playing = False
        self.update_play_icon()

    def load_and_play_new_song(self, title, artist, mood):
        self.current_song_title = title
        self.current_song_artist = artist
        self.current_mood = mood
        self.current_song_position = 0.0
        self.is_playing = True
        self.update_play_icon()
        self.start_ui_update()

    def update_play_icon(self):
        if 'play_icon' in self.ids:
            self.ids.play_icon.source = (
                "assets/pause.png" if self.is_playing else "assets/play.png"
            )

    def play_pause_toggle(self):
        if self.is_playing:
            self.stop_ui_update()
            self.is_playing = False
        else:
            self.is_playing = True
            self.start_ui_update()

        self.update_play_icon()

    def start_ui_update(self):
        if not self.update_event:
            self.update_event = Clock.schedule_interval(self.update_time, 1 / 30)

    def stop_ui_update(self):
        if self.update_event:
            self.update_event.cancel()
            self.update_event = None

    def update_time(self, dt):
        if not self.is_playing:
            return

        self.current_song_position += dt
        if self.current_song_position >= self.max_song_duration:
            self.current_song_position = 0
            self.is_playing = False
            self.update_play_icon()
            self.stop_ui_update()

    def set_song_position(self, value):
        self.current_song_position = value

    def format_time(self, seconds):
        m = int(seconds // 60)
        s = int(seconds % 60)
        return f"{m}:{s:02d}"


# --------------------------------------------------
# APP SETUP
# --------------------------------------------------

class MoodifyApp(App):

    def build(self):
        Window.size = (400, 700)

        Builder.load_file("login.kv")
        Builder.load_file("emotion.kv")
        Builder.load_file("playlist.kv")
        Builder.load_file("musicplayer.kv")

        sm = ScreenManager()
        sm.add_widget(LoginScreen(name="login"))
        sm.add_widget(EmotionScreen(name="emotion"))
        sm.add_widget(PlaylistScreen(name="playlist_screen"))
        sm.add_widget(MusicPlayerScreen(name="music_player_screen"))
        return sm

    def go_to_emotion(self, username):
        if username.strip():
            screen = self.root.get_screen("emotion")
            screen.set_username(username)
            self.root.current = "emotion"


if __name__ == "__main__":
    MoodifyApp().run()
