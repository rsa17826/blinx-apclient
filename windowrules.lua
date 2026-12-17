hl.window_rule({
	match = {
		class = "^blinx-ap-overlay$",
	},
	pin = true,
	float = true,
	no_focus = false,
	no_initial_focus = true,
	size = { "525.92800001", "348.14" },
	move = { "0", "monitor_h-348.14" },
	border_size = 0,
	no_blur = true,
	decorate = false,
	nearest_neighbor = true,
	no_dim = true,
	no_shadow = true,
	render_unfocused = true,
  border_size=0,
})
local overlay_visible = hl.window_rule({
	name = "overlay-visible-blinx",
	match = {
		class = "^blinx-ap-overlay$",
	},
	opacity = "1 override 1 override 1 override",
})

local overlay_hidden = hl.window_rule({
	name = "overlay-hidden-blinx",
	match = {
		class = "^blinx-ap-overlay$",
	},
	opacity = "0 override 0 override 0 override",
})

-- Start hidden.
overlay_visible:set_enabled(false)
overlay_hidden:set_enabled(true)

hl.on("window.active", function(w)
	if w and (w.class == "app.xemu.xemu" or w.class == "blinx-ap-overlay") then
		overlay_hidden:set_enabled(false)
		overlay_visible:set_enabled(true)
	else
		overlay_visible:set_enabled(false)
		overlay_hidden:set_enabled(true)
	end
end)
