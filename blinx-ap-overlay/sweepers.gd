extends HBoxContainer

func _on_texture_rect_gui_input(event: InputEvent, node: TextureRect, extra_arg_0: String) -> void:
  if event is InputEventMouseButton and event.button_index == MOUSE_BUTTON_LEFT and event.is_pressed():
    log.pp(extra_arg_0)
