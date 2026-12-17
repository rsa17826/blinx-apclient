extends VBoxContainer

# Called when the node enters the scene tree for the first time.
func _init() -> void:
  global.greyable.append(self)

func update():
  log.pp("zzzzzzzzzz")
  var i = 0
  for node in get_tree().get_nodes_in_group("retry"):
    i += 1
    node.use_parent_material = i <= global.I.retryHolder
  i = 0
  for node in get_tree().get_nodes_in_group("time"):
    i += 1
    log.pp(i, global.I.timeHolder)
    node.use_parent_material = i <= global.I.timeHolder
    node.visible = i <= global.I.timeHolder
  %fdm.use_parent_material = global.I.fdm
  %fdm.texture = preload("res://imgs/moves/fdm (copy 1).png") if global.I.fdm else preload("res://imgs/moves/fdm.png")
  %dbjump.use_parent_material = global.I.dbjump
  %target.use_parent_material = global.I.target
  %button.use_parent_material = global.I.button
  %moretrash.use_parent_material = global.I.moretrash
