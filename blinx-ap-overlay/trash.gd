extends VBoxContainer

# Called when the node enters the scene tree for the first time.
func _ready() -> void:
  pass # Replace with function body.

# Called every frame. 'delta' is the elapsed time since the previous frame.
func _process(delta: float) -> void: pass

func _on_texture_rect_gui_input(event: InputEvent, extra_arg_0: String) -> void:
  if event is InputEventMouseButton and event.button_index == MOUSE_BUTTON_LEFT and event.is_pressed():
    log.pp(extra_arg_0)
