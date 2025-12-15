# ========= CONFIGURACIÓN DE VENTANA (SIMULAR CELULAR) =========
from kivy.config import Config

Config.set("graphics", "width", "360")
Config.set("graphics", "height", "740")
Config.set("graphics", "resizable", "0")

# ========= IMPORTS =========
from kivy.app import App
from kivy.lang import Builder
from kivy.uix.screenmanager import ScreenManager, SlideTransition

from app.screens.menu import MenuScreen
from app.screens.recipe import RecipeScreen
from app.data.recipes import RECIPES


class ReposteriaApp(App):
    icon = "assets/icon.png"
    
    def build(self):
        Builder.load_file("kv/menu.kv")
        Builder.load_file("kv/recipe.kv")

        sm = ScreenManager(transition=SlideTransition(duration=0.25))
        sm.add_widget(MenuScreen(name="menu"))
        sm.add_widget(RecipeScreen(name="recipe"))
        return sm

    def load_recipe(self, recipe_id: str):
        data = RECIPES.get(recipe_id)
        if not data:
            return
        self.root.get_screen("recipe").set_recipe(data)


if __name__ == "__main__":
    ReposteriaApp().run()
