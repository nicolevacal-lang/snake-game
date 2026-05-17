from kivy.uix.screenmanager import Screen
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.label import Label
from kivy.uix.button import Button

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