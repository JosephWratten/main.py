from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
import webbrowser

class SpotCamApp(App):
    def build(self):
        webbrowser.open("spotcam.base44.app")
        return BoxLayout()

if __name__ == "__main__":
    SpotCamApp().run()
