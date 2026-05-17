from kivy.uix.screenmanager import Screen
from kivy.uix.floatlayout import FloatLayout
from kivy.uix.anchorlayout import AnchorLayout
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.label import Label
from kivy.uix.button import Button
from kivy.graphics import Rectangle

class ModeScreen(Screen):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        root = FloatLayout()

        with root.canvas.before:
            self.bg = Rectangle(source='assets/images/background.png',
                                pos=root.pos, size=root.size)
        root.bind(size=self.update_bg, pos=self.update_bg)

        center = AnchorLayout(anchor_x='center', anchor_y='center')
        box = BoxLayout(orientation='vertical', size_hint=(None, None), size=(250, 300), spacing=10)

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
        if self.children:
            self.bg.pos = self.children[0].pos
            self.bg.size = self.children[0].size

    def start(self, mode):
        game = self.manager.get_screen('game')
        game.set_mode(mode)
        self.manager.current = 'game'