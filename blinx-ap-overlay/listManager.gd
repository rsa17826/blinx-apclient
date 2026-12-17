extends VBoxContainer

@onready var listElem := $list
var list := []
var listItemList: Array[Node] = []
var maxLen := 10
@export var key: String

func _on_texture_rect_gui_input(event: InputEvent, node: TextureRect, extra_arg_0: String) -> void:
  if event is InputEventMouseButton and event.button_index == MOUSE_BUTTON_LEFT and event.is_pressed() and node.use_parent_material:
    log.pp(extra_arg_0)
    if len(list) < maxLen:
      list.append(extra_arg_0)
    while listElem.get_child_count() < len(list):
      var tr := TextureRect.new()
      tr.stretch_mode = TextureRect.StretchMode.STRETCH_KEEP_CENTERED
      tr.set_script(preload("res://listItem.gd"))
      tr.texture = node.texture
      tr.parent = self
      listItemList.append(tr)
      listElem.add_child(tr)
      update()

func update():
  if key == "time":
    maxLen = global.I.timeHolder
  elif key == "trash":
    maxLen = 10 if global.I.moretrash else 5
  else:
    log.err("adsadssad bad key", key)
  global.I[key] = list
  global.I.seq += 1
  global.file.write("./inventory.json", global.I)
  pass
