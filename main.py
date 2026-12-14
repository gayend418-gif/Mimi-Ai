from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.label import Label
from kivy.uix.textinput import TextInput
from kivy.uix.button import Button
from kivy.uix.scrollview import ScrollView
from kivy.core.window import Window

class MimiApp(App):
    def build(self):
        Window.clearcolor = (0.08, 0.05, 0.14, 1)

        root = BoxLayout(orientation='vertical', padding=12, spacing=10)

        title = Label(
            text='💜 MIMI AI',
            font_size='28sp',
            size_hint_y=None,
            height=65
        )
        root.add_widget(title)

        self.chat = BoxLayout(
            orientation='vertical',
            size_hint_y=None,
            spacing=12
        )
        self.chat.bind(minimum_height=self.chat.setter('height'))

        scroll = ScrollView()
        scroll.add_widget(self.chat)
        root.add_widget(scroll)

        self.add_message("Mimi", "হ্যালো! আমি Mimi। তোমার সঙ্গে কথা বলতে প্রস্তুত। ❤️")

        bottom = BoxLayout(size_hint_y=None, height=55, spacing=8)

        self.message = TextInput(
            hint_text="Mimi-কে কিছু বলো...",
            multiline=False,
            size_hint_x=0.78
        )
        self.message.bind(on_text_validate=self.send_message)

        send = Button(
            text="Send",
            size_hint_x=0.22,
            background_color=(0.55, 0.25, 0.85, 1)
        )
        send.bind(on_press=self.send_message)

        bottom.add_widget(self.message)
        bottom.add_widget(send)
        root.add_widget(bottom)

        return root

    def add_message(self, name, message):
        label = Label(
            text=f"[b]{name}:[/b] {message}",
            markup=True,
            size_hint_y=None,
            halign='left',
            valign='middle'
        )
        label.bind(width=lambda obj, width: setattr(obj, 'text_size', (width, None)))
        label.bind(texture_size=lambda obj, size: setattr(obj, 'height', size[1] + 18))
        self.chat.add_widget(label)

    def send_message(self, instance):
        text = self.message.text.strip()
        if not text:
            return

        self.add_message("You", text)
        self.add_message("Mimi", "তোমার কথা শুনছি। ❤️")

        self.message.text = ""

class MimiApplication(MimiApp):
    pass

if __name__ == '__main__':
    MimiApplication().run()
