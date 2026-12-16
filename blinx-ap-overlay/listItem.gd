extends TextureRect
var parent: Control
func _init() -> void:
  self.gui_input.connect(self.input)

func input(event: InputEvent):
  if event is InputEventMouseButton and event.is_pressed() and ((event.double_click and event.button_index == MOUSE_BUTTON_LEFT) or event.button_index == MOUSE_BUTTON_RIGHT):
    if self.is_queued_for_deletion(): return
    var idx: int = parent.listItemList.find(self)
    log.pp(idx, parent.listItemList, parent.list, self)
    assert(idx != -1)
    parent.list.remove_at(idx)
    parent.listItemList.remove_at(idx)
    parent.update()
    self.queue_free()
