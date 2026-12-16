extends TextureRect
@export var group: String
@export var id: String

func _init() -> void:
  global.greyable.append(self)

func update():
  self.use_parent_material = global.lastText[group][id]
