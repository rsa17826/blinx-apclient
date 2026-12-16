extends TextureRect
var parent: Control
var idx: int
func _init() -> void:
  self.gui_input.connect(self.input)

func input(event: InputEvent):
  if event is InputEventMouseButton and event.is_pressed() and ((event.double_click and event.button_index == MOUSE_BUTTON_LEFT) or event.button_index == MOUSE_BUTTON_RIGHT):
    if self.is_queued_for_deletion(): return
    parent.list.remove_at(idx)
    self.queue_free()
