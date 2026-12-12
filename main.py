from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.label import Label
from kivy.uix.button import Button

class MainLayout(BoxLayout):
    def __init__(self, **kwargs):
        super().__init__(orientation='vertical', padding=30, spacing=20, **kwargs)
        self.status = Label(text="AI অ্যাপ — প্রস্তুত", font_size='20sp')
        self.add_widget(self.status)
        btn = Button(text="চাপ দিন", size_hint=(1, 0.3))
        btn.bind(on_press=self.on_press)
        self.add_widget(btn)

    def on_press(self, instance):
        self.status.text = "বাটন কাজ করছে ✅"

class MyAIApp(App):
    def build(self):
        return MainLayout()

if __name__ == '__main__':
    MyAIApp().run()
