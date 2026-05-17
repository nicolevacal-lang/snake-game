import os
from random import randint
from kivy.uix.screenmanager import Screen
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.floatlayout import FloatLayout
from kivy.uix.label import Label
from kivy.uix.button import Button
from kivy.clock import Clock
from kivy.core.window import Window
from kivy.graphics import Color, Rectangle, Line, Ellipse

# FIX PATH (because inside /screens)
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

def asset(path):
    return os.path.join(BASE_DIR, path)

BLOCK = 20
FOOD_SIZE = 40


class GameScreen(Screen):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)

        self.snake = [(100, 100)]
        self.direction = (BLOCK, 0)
        self.food = (200, 200)
        self.speed = 0.2
        self.event = None
        self.score = 0
        self.game_over = False
        self.paused = False
        self.over_overlay = None

        self.main_layout = BoxLayout(orientation='vertical')

        # TOP BAR
        self.top_bar = BoxLayout(size_hint=(1, 0.1))
        self.label = Label(text='MODE: NONE')
        self.score_label = Label(text='SCORE: 0')

        self.top_bar.add_widget(self.label)
        self.top_bar.add_widget(self.score_label)

        # GAME AREA
        self.canvas_area = FloatLayout()

        with self.canvas_area.canvas.before:
            self.bg = Rectangle(
                source=asset('assets/images/background_image.png'),  # FIXED NAME
                pos=self.canvas_area.pos,
                size=self.canvas_area.size
            )

        self.canvas_area.bind(size=self.update_bg, pos=self.update_bg)

        back_btn = Button(text='Back to Menu', size_hint=(1, 0.1))
        back_btn.bind(on_press=self.back)

        self.main_layout.add_widget(self.top_bar)
        self.main_layout.add_widget(self.canvas_area)
        self.main_layout.add_widget(back_btn)

        self.add_widget(self.main_layout)

    def update_bg(self, *args):
        self.bg.pos = self.canvas_area.pos
        self.bg.size = self.canvas_area.size

    def set_mode(self, mode):
        self.label.text = f'MODE: {mode}'

        if mode == 'Easy':
            self.speed = 0.25
        elif mode == 'Medium':
            self.speed = 0.15
        elif mode == 'Hard':
            self.speed = 0.08

        self.restart()

    def generate_food(self):
        return (randint(0, 18) * BLOCK, randint(0, 25) * BLOCK)

    def restart(self):
        self.snake = [(100, 100), (80, 100), (60, 100)]
        self.direction = (BLOCK, 0)
        self.food = self.generate_food()
        self.score = 0
        self.game_over = False

        self.score_label.text = 'SCORE: 0'

        if self.event:
            self.event.cancel()

        self.event = Clock.schedule_interval(self.update, self.speed)
        self.draw()

    def draw(self):
        self.canvas_area.canvas.clear()

        with self.canvas_area.canvas:
            if len(self.snake) > 1:
                Color(0.18, 0.54, 0.20, 1)
                pts = []
                for (x, y) in self.snake:
                    pts.extend([x + BLOCK/2, y + BLOCK/2])
                Line(points=pts, width=BLOCK-2)

            Color(0.24, 0.70, 0.27, 1)
            hx, hy = self.snake[0]
            Ellipse(pos=(hx, hy), size=(BLOCK, BLOCK))

            # FOOD
            offset = (FOOD_SIZE - BLOCK) / 2
            Rectangle(
                source=asset('assets/images/apple2.png'),
                pos=(self.food[0]-offset, self.food[1]-offset),
                size=(FOOD_SIZE, FOOD_SIZE)
            )

    def update(self, dt):
        if self.game_over:
            return

        x, y = self.snake[0]
        dx, dy = self.direction
        new = (x+dx, y+dy)

        if new in self.snake or not (0 <= new[0] < 400 and 0 <= new[1] < 600):
            self.game_over = True
            return

        self.snake.insert(0, new)

        if abs(new[0]-self.food[0]) < 2 and abs(new[1]-self.food[1]) < 2:
            self.score += 1
            self.score_label.text = f'SCORE: {self.score}'
            self.food = self.generate_food()
        else:
            self.snake.pop()

        self.draw()

    def back(self, instance):
        if self.event:
            self.event.cancel()
        self.manager.current = 'dashboard'