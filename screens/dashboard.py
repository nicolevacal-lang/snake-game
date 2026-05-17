from kivy.uix.screenmanager import Screen
from kivy.uix.floatlayout import FloatLayout
from kivy.uix.anchorlayout import AnchorLayout
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.label import Label
from kivy.uix.button import Button
from kivy.graphics import Rectangle
from kivy.app import App

class Dashboard(Screen):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        root = FloatLayout()

        with root.canvas.before:
            self.bg = Rectangle(source='assets/images/background.png',
                                pos=root.pos, size=root.size)
        root.bind(size=self.update_bg, pos=self.update_bg)

        center = AnchorLayout(anchor_x='center', anchor_y='center')
        box = BoxLayout(orientation='vertical', size_hint=(None, None), size=(250, 250), spacing=10)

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
        if self.children:
            self.bg.pos = self.children[0].pos
            self.bg.size = self.children[0].size