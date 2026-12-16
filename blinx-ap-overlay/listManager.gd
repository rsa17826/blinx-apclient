extends VBoxContainer

@onready var listElem := $list
var list := []
var maxLen := 10

func _on_texture_rect_gui_input(event: InputEvent, node: TextureRect, extra_arg_0: String) -> void:
  if event is InputEventMouseButton and event.button_index == MOUSE_BUTTON_LEFT and event.is_pressed():
    log.pp(extra_arg_0)
    if len(list) < maxLen:
      list.append(extra_arg_0)
    while listElem.get_child_count() < len(list):
      var tr := TextureRect.new()
      tr.stretch_mode = TextureRect.StretchMode.STRETCH_KEEP_CENTERED
      tr.set_script(preload("res://listItem.gd"))
      tr.texture = node.texture
      tr.parent = self
      tr.idx = len(list) - 1
      listElem.add_child(tr)
