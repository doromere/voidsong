translate russian python:
    gui.text_font = "DejaVuSans.ttf"
    gui.name_text_font = "DejaVuSans.ttf"
    gui.interface_text_font = "DejaVuSans.ttf"
    gui.button_text_font = "DejaVuSans.ttf"
    gui.choice_button_text_font = "DejaVuSans.ttf"

    for _orig_font in (
        "fonts/novaflat.ttf",
        "fonts/chakra_petch_regular.ttf",
        "fonts/megrim.ttf",
    ):
        config.font_replacement_map[(_orig_font, False, False)] = ("DejaVuSans.ttf", False, False)
        config.font_replacement_map[(_orig_font, True, False)] = ("DejaVuSans-Bold.ttf", False, False)
        config.font_replacement_map[(_orig_font, False, True)] = ("DejaVuSans.ttf", False, True)
        config.font_replacement_map[(_orig_font, True, True)] = ("DejaVuSans-Bold.ttf", False, True)

translate russian style navigation_button_text:
    font "fonts/metrolox.ttf"
    size 25

translate russian style game_menu_label_text:
    font "fonts/metrolox.ttf"
