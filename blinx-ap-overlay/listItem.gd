extends TextureRect
func _init() -> void:
  self.gui_input.connect(self.input)

func input(event: InputEvent):
  breakpoint
  if event is InputEventMouseButton and event.button_index == MOUSE_BUTTON_LEFT and event.is_pressed():
    log.pp(event)
