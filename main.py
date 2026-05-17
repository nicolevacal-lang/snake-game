from kivy.app import App
from kivy.uix.screenmanager import ScreenManager, Screen
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.anchorlayout import AnchorLayout
from kivy.uix.button import Button
from kivy.uix.label import Label
from kivy.uix.floatlayout import FloatLayout
from kivy.core.window import Window
from kivy.clock import Clock
from kivy.graphics import Color, Rectangle, Line, Ellipse
from random import randint

# Window Setup
Window.size = (400, 600)

BLOCK = 20
FOOD_SIZE = 40  # <--- Change this number to make the apple bigger or smaller!


# ---------------- DASHBOARD ----------------
class Dashboard(Screen):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)

        root = FloatLayout()

        # BACKGROUND
        with root.canvas.before:
            self.bg = Rectangle(source='assets/images/background.png',
                                pos=root.pos, size=root.size)
        root.bind(size=self.update_bg, pos=self.update_bg)

        center = AnchorLayout(anchor_x='center', anchor_y='center')

        box = BoxLayout(
            orientation='vertical',
            size_hint=(None, None),
            size=(250, 250),
            spacing=10
        )

        title = Label(text='SNAKE GAME', font_size=28)
        start = Button(text='Start Game')
        about = Button(text='About')
        exit_btn = Button(text='Exit')

        start.bind(on_press=lambda x: setattr(self.manager, 'current', 'modes'))
        about.bind(on_press=lambda x: setattr(self.manager, 'current', 'about'))
        exit_btn.bind(on_press=lambda x: App.get_running_app().stop())

        box.add_widget(title)
        box.add_widget(start)
        box.add_widget(about)
        box.add_widget(exit_btn)

        center.add_widget(box)
        root.add_widget(center)
        self.add_widget(root)

    def update_bg(self, *args):
        self.bg.pos = self.children[0].pos
        self.bg.size = self.children[0].size


# ---------------- MODE SCREEN ----------------
class ModeScreen(Screen):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)

        root = FloatLayout()

        # BACKGROUND
        with root.canvas.before:
            self.bg = Rectangle(source='assets/images/background.png',
                                pos=root.pos, size=root.size)
        root.bind(size=self.update_bg, pos=self.update_bg)
        center = AnchorLayout(anchor_x='center', anchor_y='center')

        box = BoxLayout(
            orientation='vertical',
            size_hint=(None, None),
            size=(250, 300),
            spacing=10
        )

        title = Label(text='SELECT MODE', font_size=26)

        easy = Button(text='Easy')
        medium = Button(text='Medium')
        hard = Button(text='Hard')
        back = Button(text='Back')

        easy.bind(on_press=lambda x: self.start('Easy'))
        medium.bind(on_press=lambda x: self.start('Medium'))
        hard.bind(on_press=lambda x: self.start('Hard'))
        back.bind(on_press=lambda x: setattr(self.manager, 'current', 'dashboard'))

        box.add_widget(title)
        box.add_widget(easy)
        box.add_widget(medium)
        box.add_widget(hard)
        box.add_widget(back)

        center.add_widget(box)
        root.add_widget(center)
        self.add_widget(root)

    def update_bg(self, *args):
        self.bg.pos = self.children[0].pos
        self.bg.size = self.children[0].size

    def start(self, mode):
        game = self.manager.get_screen('game')
        game.set_mode(mode)
        self.manager.current = 'game'


# ---------------- GAME SCREEN ----------------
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

        # BACKGROUND GRID
        with self.canvas_area.canvas.before:
            self.bg = Rectangle(
                source='assets/images/bacground_image.png',
                pos=self.canvas_area.pos,
                size=self.canvas_area.size
            )

        self.canvas_area.bind(size=self.update_bg, pos=self.update_bg)

        # BACK BUTTON
        back_btn = Button(text='Back to Menu', size_hint=(1, 0.1))
        back_btn.bind(on_press=self.back)

        self.main_layout.add_widget(self.top_bar)
        self.main_layout.add_widget(self.canvas_area)
        self.main_layout.add_widget(back_btn)

        self.add_widget(self.main_layout)

    def on_enter(self, *args):
        Window.bind(on_key_down=self.key_input)

    def on_pre_leave(self, *args):
        Window.unbind(on_key_down=self.key_input)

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
        cols = int(self.canvas_area.width // BLOCK) - 1
        rows = int(self.canvas_area.height // BLOCK) - 1

        food_x = self.canvas_area.x + (randint(0, max(0, cols)) * BLOCK)
        food_y = self.canvas_area.y + (randint(0, max(0, rows)) * BLOCK)
        return (food_x, food_y)

    def restart(self):
        if self.over_overlay:
            self.canvas_area.remove_widget(self.over_overlay)
            self.over_overlay = None

        start_x = self.canvas_area.x + (BLOCK * 5)
        start_y = self.canvas_area.y + (BLOCK * 5)

        self.snake = [
            (start_x, start_y),
            (start_x - BLOCK, start_y),
            (start_x - (BLOCK * 2), start_y)
        ]

        self.direction = (BLOCK, 0)
        self.food = self.generate_food()
        self.score = 0
        self.game_over = False
        self.paused = False

        self.score_label.text = 'SCORE: 0'

        if self.event:
            self.event.cancel()

        self.event = Clock.schedule_interval(self.update, self.speed)
        self.draw()

    def draw(self):
        self.canvas_area.canvas.clear()

        with self.canvas_area.canvas:
            # 1. DRAW SMOOTH NORMAL SNAKE
            if len(self.snake) > 1:
                Color(0.18, 0.54, 0.20, 1)  # Green Body Color
                line_points = []
                for (x, y) in self.snake:
                    line_points.extend([x + BLOCK / 2, y + BLOCK / 2])
                Line(points=line_points, width=BLOCK - 2, joint='round', cap='round')

            # DRAW HEAD OVERLAY
            Color(0.24, 0.70, 0.27, 1)
            hx, hy = self.snake[0]
            Ellipse(pos=(hx, hy), size=(BLOCK, BLOCK))

            # DRAW SNAKE EYE
            Color(1, 0.85, 0)
            Ellipse(pos=(hx + BLOCK / 3, hy + BLOCK / 3), size=(4, 4))

            # 2. DRAW THE APPLE FOOD (With center offset calibration)
            Color(1, 1, 1, 1)

            # This Centers the larger image perfectly over the smaller movement block
            offset = (FOOD_SIZE - BLOCK) / 2
            food_render_x = self.food[0] - offset
            food_render_y = self.food[1] - offset

            Rectangle(
                source='assets/images/apple2.png',
                pos=(food_render_x, food_render_y),
                size=(FOOD_SIZE, FOOD_SIZE)
            )

    def update(self, dt):
        if self.paused or self.game_over:
            return

        head_x, head_y = self.snake[0]
        dx, dy = self.direction
        new_head = (head_x + dx, head_y + dy)

        if (new_head in self.snake or
                new_head[0] < self.canvas_area.x or new_head[0] >= self.canvas_area.right or
                new_head[1] < self.canvas_area.y or new_head[1] >= self.canvas_area.top):

            self.game_over = True
            if self.event:
                self.event.cancel()

            # GAME OVER OVERLAY
            self.over_overlay = BoxLayout(
                orientation='vertical',
                size_hint=(None, None),
                size=(300, 200),
                pos_hint={'center_x': 0.5, 'center_y': 0.5},
                spacing=10
            )

            with self.over_overlay.canvas.before:
                Color(0, 0, 0, 0.75)
                self.over_overlay.bg = Rectangle(pos=self.over_overlay.pos, size=self.over_overlay.size)

            self.over_overlay.bind(pos=self.update_overlay, size=self.update_overlay)

            self.over_overlay.add_widget(Label(text='GAME OVER', font_size=32, color=(1, 0, 0, 1)))
            self.over_overlay.add_widget(Label(text=f'FINAL SCORE: {self.score}'))
            self.over_overlay.add_widget(Label(text='Press R to Restart', font_size=14))

            self.canvas_area.add_widget(self.over_overlay)
            return

        self.snake.insert(0, new_head)

        if abs(new_head[0] - self.food[0]) < 2 and abs(new_head[1] - self.food[1]) < 2:
            self.score += 1
            self.score_label.text = f'SCORE: {self.score}'
            self.food = self.generate_food()
        else:
            self.snake.pop()

        self.draw()

    def update_overlay(self, instance, *args):
        instance.bg.pos = instance.pos
        instance.bg.size = instance.size

    def key_input(self, window, key, *args):
        if key == ord('r'):
            self.restart()

        if (key == 273 or key == ord('w')) and self.direction != (0, -BLOCK):
            self.direction = (0, BLOCK)
        elif (key == 274 or key == ord('s')) and self.direction != (0, BLOCK):
            self.direction = (0, -BLOCK)
        elif (key == 275 or key == ord('d')) and self.direction != (-BLOCK, 0):
            self.direction = (BLOCK, 0)
        elif (key == 276 or key == ord('a')) and self.direction != (BLOCK, 0):
            self.direction = (-BLOCK, 0)

    def back(self, instance):
        if self.event:
            self.event.cancel()
        if self.over_overlay:
            self.canvas_area.remove_widget(self.over_overlay)
            self.over_overlay = None
        self.manager.current = 'dashboard'


# ---------------- ABOUT ----------------
class AboutScreen(Screen):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)

        layout = BoxLayout(orientation='vertical', padding=20)

        layout.add_widget(Label(
            text='SNAKE GAME\n\nBSIT Project\nCreated by YOU',
            font_size=20,
            halign='center'
        ))

        back = Button(text='Back', size_hint=(1, 0.15))
        back.bind(on_press=lambda x: setattr(self.manager, 'current', 'dashboard'))

        layout.add_widget(back)
        self.add_widget(layout)


# ---------------- APP ----------------
class SnakeApp(App):
    def build(self):
        sm = ScreenManager()
        sm.add_widget(Dashboard(name='dashboard'))
        sm.add_widget(ModeScreen(name='modes'))
        sm.add_widget(GameScreen(name='game'))
        sm.add_widget(AboutScreen(name='about'))
        return sm


if __name__ == '__main__':
    SnakeApp().run()