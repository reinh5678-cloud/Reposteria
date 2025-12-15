from kivy.uix.screenmanager import Screen
from kivy.uix.image import Image
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.label import Label
from kivy.factory import Factory

from app.data.recipes import RECIPES


class MenuScreen(Screen):
    built = False

    def on_enter(self, *args):
        if not self.built:
            self.build_cards()
            self.built = True

    def build_cards(self):
        box = self.ids.cards_box
        box.clear_widgets()

        for recipe_id, data in RECIPES.items():
            title = data.get("title", recipe_id)
            desc = data.get("desc", "")
            img = data.get("image", "")

            # Crear Card definido en KV (Factory.Card)
            card = Factory.Card()
            card.bind(on_release=lambda _c, rid=recipe_id: self.open_recipe(rid))

            # Imagen
            thumb = Image(
                source=img,
                size_hint_x=None,
                width=100,
                allow_stretch=True,
                keep_ratio=True,
            )

            # Textos
            texts = BoxLayout(orientation="vertical", size_hint_x=1, spacing=6)

            t1 = Label(
                text=title,
                font_size=18,
                bold=True,
                color=(0.07, 0.07, 0.07, 1),
                halign="left",
                valign="middle",
            )
            t1.bind(size=lambda s, *_: setattr(s, "text_size", s.size))

            t2 = Label(
                text=desc,
                font_size=14,
                color=(0.42, 0.42, 0.42, 1),
                halign="left",
                valign="middle",
            )
            t2.bind(size=lambda s, *_: setattr(s, "text_size", s.size))

            texts.add_widget(t1)
            texts.add_widget(t2)

            card.add_widget(thumb)
            card.add_widget(texts)

            box.add_widget(card)

    def open_recipe(self, recipe_id: str):
        from kivy.app import App
        App.get_running_app().load_recipe(recipe_id)
        self.manager.current = "recipe"
