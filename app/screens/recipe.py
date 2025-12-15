from kivy.uix.screenmanager import Screen
from kivy.properties import StringProperty, ListProperty


class RecipeScreen(Screen):
    recipe_title = StringProperty("")
    recipe_image = StringProperty("")
    ingredients = ListProperty([])
    total_text = StringProperty("Total: S/ 0.00")

    def set_recipe(self, data: dict):
        self.recipe_title = data.get("title", "")
        self.recipe_image = data.get("image", "")
        self.ingredients = list(data.get("ingredients", []))

        # Guardamos lo que el usuario escribe (por ingrediente)
        self.entries = [{"qty": "1", "price": ""} for _ in self.ingredients]

        self.build_ingredients_list()
        self._set_total(0.0)

    def add_ingredient(self, name: str):
        name = (name or "").strip()
        if not name:
            return

        self._sync_entries_from_inputs()

        self.ingredients.append(name)
        self.entries.append({"qty": "1", "price": ""})

        try:
            self.ids.new_ing.text = ""
        except Exception:
            pass

        self.build_ingredients_list()

    def _sync_entries_from_inputs(self):
        if not hasattr(self, "rows"):
            return

        for i, (qty_input, price_input) in enumerate(self.rows):
            if i >= len(self.entries):
                self.entries.append({"qty": "1", "price": ""})

            self.entries[i]["qty"] = (qty_input.text or "").strip()
            self.entries[i]["price"] = (price_input.text or "").strip()

    def build_ingredients_list(self):
        box = self.ids.ingredients_box
        box.clear_widgets()

        from kivy.uix.boxlayout import BoxLayout
        from kivy.uix.label import Label
        from kivy.uix.textinput import TextInput

        self.rows = []

        TEXT_BLACK = (0.07, 0.07, 0.07, 1)
        TEXT_GRAY = (0.35, 0.35, 0.35, 1)
        INPUT_BG = (0.95, 0.95, 0.95, 1)

        # Encabezado
        header = BoxLayout(size_hint_y=None, height=35, spacing=10)
        for txt, w in [("Ingrediente", 0.5), ("Cant.", 0.2), ("Precio", 0.3)]:
            lbl = Label(
                text=txt,
                bold=True,
                size_hint_x=w,
                halign="center" if txt != "Ingrediente" else "left",
                valign="middle",
                color=TEXT_GRAY
            )
            lbl.bind(size=lambda s, *_: setattr(s, "text_size", s.size))
            header.add_widget(lbl)
        box.add_widget(header)

        # Filas
        for i, ing in enumerate(self.ingredients):
            row = BoxLayout(size_hint_y=None, height=45, spacing=10)

            lbl = Label(
                text=ing,
                font_size=16,
                size_hint_x=0.5,
                halign="left",
                valign="middle",
                color=TEXT_BLACK
            )
            lbl.bind(size=lambda s, *_: setattr(s, "text_size", s.size))

            qty = TextInput(
                hint_text="1",
                multiline=False,
                input_filter="float",
                font_size=16,
                halign="center",
                size_hint_x=0.2,
                background_normal="",
                background_active="",
                background_color=INPUT_BG,
                foreground_color=(0, 0, 0, 1),
                cursor_color=(0, 0, 0, 1),
            )

            price = TextInput(
                hint_text="0",
                multiline=False,
                input_filter="float",
                font_size=16,
                halign="center",
                size_hint_x=0.3,
                background_normal="",
                background_active="",
                background_color=INPUT_BG,
                foreground_color=(0, 0, 0, 1),
                cursor_color=(0, 0, 0, 1),
            )

            # Precargar valores
            if i < len(self.entries):
                qty.text = self.entries[i].get("qty", "1")
                price.text = self.entries[i].get("price", "")

            row.add_widget(lbl)
            row.add_widget(qty)
            row.add_widget(price)

            box.add_widget(row)
            self.rows.append((qty, price))

    def _to_float(self, txt: str, default: float) -> float:
        txt = (txt or "").strip().replace(",", ".")
        if txt == "":
            return default
        try:
            return float(txt)
        except ValueError:
            return default

    def _set_total(self, total: float):
        self.total_text = f"Total: S/ {total:.2f}"

        # ✅ Actualiza directo el label del total (evita problemas de binding/replace)
        try:
            self.ids.total_value.text = f"S/ {total:.2f}"
        except Exception:
            pass

    def calculate_total(self):
        total = 0.0

        for qty_input, price_input in getattr(self, "rows", []):
            qty_txt = (qty_input.text or "").strip()
            price_txt = (price_input.text or "").strip()

            # Si el usuario no escribió nada, usa hint_text
            if qty_txt == "":
                qty_txt = (qty_input.hint_text or "1").strip()
            if price_txt == "":
                price_txt = (price_input.hint_text or "0").strip()

            qty = self._to_float(qty_txt, 1.0)
            price = self._to_float(price_txt, 0.0)

            total += qty * price

        self._set_total(total)
        self._sync_entries_from_inputs()

    def clear_prices(self):
        for qty_input, price_input in getattr(self, "rows", []):
            qty_input.text = "1"
            price_input.text = ""

        for e in getattr(self, "entries", []):
            e["qty"] = "1"
            e["price"] = ""

        self._set_total(0.0)

    def go_back(self):
        self.manager.transition.direction = "right"
        self.manager.current = "menu"
