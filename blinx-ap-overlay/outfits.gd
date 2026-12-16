extends GridContainer

func _on_texture_rect_gui_input(event: InputEvent, node: TextureRect, extra_arg_0: String) -> void:
  if event is InputEventMouseButton and event.button_index == MOUSE_BUTTON_LEFT and event.is_pressed():
    global.I.outfit = extra_arg_0
    global.I.seq += 1
    global.file.write("./inventory.json", global.I)
    log.pp("outfit", extra_arg_0)
