works only on the file blinx the time sweeper (asia) (en,ja).xiso.iso/ntsc-j v4 - and original release not platinum hits version

![.](.gitimgs/a.png)
![.](.gitimgs/s.png)

---

default.xbe hashes
| md5 | sha256 | crc |
| :------------------------------- | ---------------------------------------------------------------- | :------- |
| ff9223760b09930de33827f07e5e39bb | 00176a5adf0418be5d1ac6d18c18105c0528f23e76525fea575ef799c2893474 | c01175a2 |

---

## checks:

- each time holder
- each retry holder
- each unique sweeper from each shop - all generic t2/t3 are counted as the same item
- each cat medal
- each level completed

## items:

- fdm
- dbjump
- each time power
- each unique sweeper type
- each level
- each time holder
- each retry holder
- ability to press buttons
- ability to hit targets - TODO
- each shop entrance - TODO

## setup and running
- requires the input manager server to be started to lock the mouse - https://github.com/rsa17826/input-manager
- requires xemu installed
- the tracker requires godot installed as name `godot-newest` - version is 4.8.beta2.official.cafc17a19 but many recent ones should work
- run ./xemu to start xemu with the required flags
- open the iso in xemu
- run ./patch
- run ./start server-ip ap-name
- create a new save and exit level 1-1
- WARNING: DO NOT use an old save or it will send out many unearned checks so make sure to select the correct slot - if unsure what slot is what run `./start` with no server
  - if in more than 3 games at a single time creating a new save every time should not cause any issues
- click the trash, or time controls if enabled, on the tracker when unlocked to add them to the inventory reloaded every level entrance - restart level to apply changes
- rclick/dbclick a trash/time control from the inventory to remove it - restart level to apply changes
- click an unlocked sweeper to equip it - restart level to apply changes
- click an outfit to equip it - NOTE only takes affect when exiting and entering a level, restarting doesn't work for this change like it does for the rest

## spweed
- all cutscenes are skipped
- tutorial popups don't lock the player inplace

apworld: https://github.com/rsa17826/blinx-apworld/
