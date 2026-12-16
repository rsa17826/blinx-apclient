extends TextureRect
@export var group: String
@export var id: String
@export var checkId: String

func _init() -> void:
  global.greyable.append(self)

func update():
  checkId = checkId if checkId != "" else id
  self.use_parent_material = global.I.unlocked[group][checkId]
