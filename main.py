from datetime import datetime, timezone
from kivy.app import App
from kivy.clock import Clock
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.label import Label

class WRSApp(App):
    def build(self):
        self.title = "WRS Alliance UTC"
        box = BoxLayout(orientation="vertical", padding=20)
        self.lbl = Label(text="Loading UTC...", font_size="24sp")
        box.add_widget(self.lbl)
        Clock.schedule_interval(self.tick, 1)
        return box
    def tick(self, _dt):
        self.lbl.text = "UTC: " + datetime.now(timezone.utc).strftime("%%H:%%M:%%S")

if __name__ == "__main__":
    WRSApp().run()
