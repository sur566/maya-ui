import os
import math
import random

from PIL import Image as PILImage
from kivy.app import App
from kivy.clock import Clock
from kivy.core.window import Window
from kivy.graphics import Color, Ellipse, Line, Rectangle
from kivy.uix.floatlayout import FloatLayout
from kivy.uix.widget import Widget
from kivy.uix.label import Label
from kivy.utils import get_color_from_hex


Window.clearcolor = get_color_from_hex("#050914")


class ParticleBackground(Widget):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.particles = []
        self.bind(size=self.reset_particles)
        Clock.schedule_interval(self.update_particles, 1 / 30)

    def reset_particles(self, *args):
        self.particles = [
            [
                random.uniform(0, max(1, self.width)),
                random.uniform(0, max(1, self.height)),
                random.uniform(-0.35, 0.35),
                random.uniform(-0.35, 0.35),
                random.uniform(1.0, 2.5),
            ]
            for _ in range(65)
        ]

    def update_particles(self, dt):
        if not self.width or not self.height:
            return

        for p in self.particles:
            p[0] = (p[0] + p[2]) % self.width
            p[1] = (p[1] + p[3]) % self.height

        self.canvas.clear()

        with self.canvas:
            for i, p in enumerate(self.particles):
                x, y, vx, vy, radius = p

                Color(0.15, 0.85, 1.0, 0.65)
                Ellipse(
                    pos=(x, y),
                    size=(radius * 2, radius * 2)
                )

                for other in self.particles[i + 1:]:
                    dx = x - other[0]
                    dy = y - other[1]
                    distance = math.sqrt(dx * dx + dy * dy)

                    if distance < 115:
                        alpha = (1 - distance / 115) * 0.22
                        Color(0.10, 0.65, 1.0, alpha)
                        Line(
                            points=[x, y, other[0], other[1]],
                            width=0.6
                        )

            # Subtle horizontal scanlines
            Color(0.1, 0.55, 0.9, 0.035)
            y = 0
            while y < self.height:
                Line(points=[0, y, self.width, y], width=0.5)
                y += 5


class AnimatedOrb(Widget):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)

        self.gif_path = os.path.join(
            os.path.dirname(__file__), "orb.gif"
        )

        self.gif = PILImage.open(self.gif_path)
        self.frame_count = getattr(self.gif, "n_frames", 1)
        self.frame_index = 0

        self.frame_width = 400
        self.frame_height = 300

        self.texture = None
        self.rectangle = None

        self.load_first_frame()
        self.bind(pos=self.update_rectangle, size=self.update_rectangle)

        Clock.schedule_interval(self.next_frame, 1 / 30)

    def load_first_frame(self):
        self.gif.seek(0)
        frame = self.gif.convert("RGBA")
        frame.thumbnail(
            (self.frame_width, self.frame_height),
            PILImage.Resampling.LANCZOS
        )

        self.frame_width, self.frame_height = frame.size

        self.texture = self.make_texture(frame)

        with self.canvas:
            Color(1, 1, 1, 1)
            self.rectangle = Rectangle(
                texture=self.texture,
                pos=self.pos,
                size=self.size
            )

        self.update_rectangle()

    def make_texture(self, frame):
        texture = self.texture

        if texture is None:
            from kivy.graphics.texture import Texture
            texture = Texture.create(
                size=frame.size,
                colorfmt="rgba"
            )
            texture.flip_vertical()

        texture.blit_buffer(
            frame.tobytes(),
            colorfmt="rgba",
            bufferfmt="ubyte"
        )
        return texture

    def next_frame(self, dt):
        try:
            self.frame_index = (self.frame_index + 1) % self.frame_count
            self.gif.seek(self.frame_index)

            frame = self.gif.convert("RGBA")
            frame.thumbnail(
                (self.frame_width, self.frame_height),
                PILImage.Resampling.LANCZOS
            )

            self.texture = self.make_texture(frame)

            if self.rectangle:
                self.rectangle.texture = self.texture

        except Exception as error:
            print("MAYA orb animation:", error)

    def update_rectangle(self, *args):
        if self.rectangle:
            self.rectangle.pos = self.pos
            self.rectangle.size = self.size


class MayaScreen(FloatLayout):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)

        self.background = ParticleBackground(
            size_hint=(1, 1),
            pos_hint={"x": 0, "y": 0}
        )
        self.add_widget(self.background)

        self.orb = AnimatedOrb(
            size_hint=(0.94, 0.62),
            pos_hint={"center_x": 0.5, "center_y": 0.53}
        )
        self.add_widget(self.orb)

        self.title = Label(
            text="[b]M A Y A[/b]",
            markup=True,
            font_size="34sp",
            color=(0.75, 0.95, 1, 1),
            size_hint=(1, 0.10),
            pos_hint={"center_x": 0.5, "top": 0.98}
        )
        self.add_widget(self.title)

        self.subtitle = Label(
            text="PERSONAL AI ASSISTANT",
            font_size="12sp",
            color=(0.25, 0.75, 1, 0.9),
            size_hint=(1, 0.06),
            pos_hint={"center_x": 0.5, "y": 0.12}
        )
        self.add_widget(self.subtitle)

        self.status = Label(
            text="AI CORE INITIALIZING",
            font_size="11sp",
            color=(0.3, 0.85, 1, 0.8),
            size_hint=(1, 0.05),
            pos_hint={"center_x": 0.5, "y": 0.06}
        )
        self.add_widget(self.status)


class MayaApp(App):
    def build(self):
        self.title = "MAYA AI"
        return MayaScreen()


if __name__ == "__main__":
    MayaApp().run()
