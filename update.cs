
/* WARNING: Globals starting with '_' overlap smaller symbols at the same address */
/* called once per character (player 0x4eaa20, other 0x4ead04); has the param_1 != g_player branches
    */

void __cdecl Character_Update(Character *character)

{
  float fVar1;
  undefined *puVar2;
  ushort *puVar3;
  char *pcVar4;
  float fVar5;
  bool bVar6;
  float fVar7;
  byte bVar8;
  char cVar9;
  undefined1 uVar10;
  short sVar11;
  short sVar12;
  undefined2 uVar13;
  int iVar14;
  int iVar15;
  int iVar16;
  byte *pbVar17;
  byte *pbVar18;
  undefined1 *puVar19;
  short *psVar20;
  char cVar21;
  float *pfVar22;
  uint uVar23;
  byte **ppbVar24;
  short *psVar25;
  float10 fVar26;
  float10 extraout_ST0;
  float10 extraout_ST0_00;
  float10 extraout_ST1;
  undefined4 uVar27;
  char *local_2b0;
  byte *local_2ac;
  undefined1 *local_2a8;
  byte *local_2a4;
  byte *local_2a0;
  short *local_29c;
  byte *local_298;
  byte *local_294;
  float local_290;
  byte *local_28c;
  undefined4 local_288;
  byte *local_284;
  float local_280;
  undefined *local_27c;
  byte *local_278;
  byte *local_274;
  undefined1 *local_270;
  byte *local_26c;
  undefined4 local_268;
  float local_264 [3];
  undefined1 *local_258;
  float local_254;
  byte *local_250;
  undefined1 *local_24c;
  byte *local_248;
  undefined4 local_244;
  byte *local_240;
  undefined1 *local_23c;
  byte *local_238;
  float local_230;
  byte *local_22c;
  float local_228;
  byte *local_224;
  undefined4 local_220;
  float local_21c;
  float local_218;
  float local_214;
  byte *local_210;
  undefined1 *local_20c;
  float local_208;
  int local_204;
  byte *local_200;
  undefined1 *local_1fc;
  byte *local_1f8;
  int local_1f0;
  float local_1ec;
  float local_1e8 [4];
  int local_1d8;
  float local_1d4 [2];
  byte *local_1cc;
  float local_1c4 [3];
  byte *local_1b8;
  undefined1 *local_1b4;
  float local_1b0;
  int local_1ac;
  float local_1a8;
  byte *local_1a4;
  byte *local_1a0;
  float local_19c;
  byte *local_198;
  byte *local_194;
  float local_190;
  byte *local_18c;
  undefined1 local_140 [4];
  float afStack_13c [15];
  undefined1 local_100 [64];
  undefined1 local_c0 [64];
  undefined1 local_80 [64];
  float local_40 [16];

  local_1f0 = (int)*(char *)character;
  sVar11 = character->maybe_stick_angle;
  local_1ac = 0;
  local_1ec = 0.0;
  local_284 = (byte *)0x0;
  local_230 = 0.0;
  local_29c = (short *)(uint)(0 < sVar11);
  cVar21 = character->field_0x13;
  if ('\0' < cVar21) {
    character->field_0x13 = cVar21 + -1;
  }
  local_2a4 = (byte *)(uint)('\0' < cVar21);
  uVar23 = maybe_g_active_slot;
  if (character != g_player) {
    uVar23 = maybe_g_active_slot + 1 & 0x80000003;
    if ((int)uVar23 < 0) {
      uVar23 = (uVar23 - 1 | 0xfffffffc) + 1;
    }
    local_29c = (short *)0x1;
  }
  local_1d8 = (int)(char)character->field_0x2;
  local_204 = (int)(char)character->field_0x1d;
  character->field_0x1e = character->field_0x1d;
  if (DAT_00509884 == 0) {
    local_2a0 = (byte *)(uVar23 * 0x1e4 + maybe_g_slot_state_array);
  }
  else {
    local_2a0 = &DAT_0062e3c0;
  }
  if (DAT_00509728 == 9) {
    local_29c = (short *)0x1;
  }
  if (DAT_0050972c != 0) {
    local_29c = (short *)0x1;
  }
  if (DAT_009df000 == 1) {
    local_29c = (short *)0x1;
  }
  if ((DAT_0076cec4 != 0) && (DAT_008dcd00 != 0)) {
    local_29c = (short *)0x1;
  }
  if (DAT_00509728 != 3) {
    character->field_0x25 = 0;
  }
  local_2ac = *(byte **)(local_2a0 + 0x14);
  local_298 = *(byte **)(local_2a0 + 0x18);
  fVar1 = *(float *)&character->field_0x3c - (float)local_2ac;
  fVar5 = *(float *)&character->field_0x40 - (float)local_298;
  fVar26 = (float10)FUN_0009f540(fVar1 * fVar1 + fVar5 * fVar5);
  pbVar18 = local_2a0;
  if (fVar26 <= (float10)1.0) {
    character->field_0x24 = 0;
  }
  else {
    character->field_0x24 = 1;
  }
  *(byte **)&character->field_0x3c = local_2ac;
  *(byte **)&character->field_0x40 = local_298;
  if (0 < sVar11) {
    if (character->field_0x24 != '\0') {
      character->maybe_stick_angle = character->maybe_stick_angle + -4;
    }
    character->maybe_stick_angle = character->maybe_stick_angle + -1;
    if (character->maybe_stick_angle < 0) {
      character->maybe_stick_angle = 0;
    }
    local_21c = character->position[0];
    local_214 = character->position[2];
    local_218 = character->position[1] - 5.0;
    local_210 = (byte *)0x0;
    local_20c = (undefined1 *)0x40c00000;
    local_208 = 0.0;
    iVar14 = FUN_000c4d40(&local_21c,local_1c4,local_264,&local_254,&local_1d8,0,0,0,1);
    if (iVar14 != 0) {
      fVar26 = (float10)FUN_0002c080(local_264[0]);
      if (fVar26 < (float10)1.0 != (fVar26 == (float10)1.0)) {
        character->position[0] = local_264[0] * 4.0 + character->position[0];
      }
      fVar26 = (float10)FUN_0002c080(local_264[2]);
      if (fVar26 < (float10)1.0 != (fVar26 == (float10)1.0)) {
        character->position[2] = local_264[2] * 4.0 + character->position[2];
      }
    }
    local_1ec = character->position[1] - 5.0;
    iVar14 = FUN_000c4620(character->position[0],local_1ec,character->position[2],
                          character->position[0],local_1ec,character->position[2],0x40a80000,
                          local_1e8,7,&local_254,&local_1d8,local_264,0);
    if (iVar14 == 0) {
      return;
    }
    character->position[1] = local_1e8[1] + 5.0;
    character->position[0] = local_1e8[0];
    character->position[2] = local_1e8[2];
    fVar26 = (float10)FUN_0002c080(local_264[0]);
    if (fVar26 < (float10)1.0 != (fVar26 == (float10)1.0)) {
      character->position[0] = local_264[0] * 4.0 + character->position[0];
    }
    fVar26 = (float10)FUN_0002c080(local_264[2]);
    if (fVar26 < (float10)1.0 == (fVar26 == (float10)1.0)) {
      return;
    }
    character->position[2] = local_264[2] * 4.0 + character->position[2];
    return;
  }
  cVar21 = character->field_0x1c;
  if (((((cVar21 < '\x01') && (DAT_00509728 != 6)) && (cVar9 = character->field_0x2, cVar9 != '\v'))
      && ((cVar9 != '\n' && (cVar9 != '\f')))) && (cVar9 != '\x1d')) {
    switch(cVar9) {
    case '\0':
    case '\x04':
    case '\x06':
    case '\a':
    case '\b':
    case '\x12':
    case '\x13':
    case '\x16':
    case '\x18':
    case '\x19':
    case '\x1a':
    case '\x1b':
    case '\x1c':
    case '\x1e':
    case ' ':
      if (character->field_0x44 != '\x03') {
        *(undefined2 *)&character->field_0x5e = 0;
      }
    }
  }
  cVar9 = character->field_0x1d;
  switch(cVar9) {
  case '\x02':
  case '\x05':
    *(float *)&character->field_0xb8 = DAT_00509828 * *(float *)&character->field_0x2d0;
    fVar1 = DAT_00509828 * *(float *)&character->field_0x2d8;
    goto LAB_000d4b10;
  case '\x03':
  case '\x06':
    local_284 = (byte *)0x1;
    *(float *)&character->field_0xb8 = DAT_00509828 * *(float *)&character->field_0x2d0;
    fVar1 = DAT_00509828;
    character->field_0x14 = 7;
    fVar1 = fVar1 * *(float *)&character->field_0x2d8;
    *(undefined2 *)&character->field_0x16 = 10;
LAB_000d4b10:
    *(float *)&character->field_0xc0 = fVar1;
    break;
  case '\x04':
  case '\a':
    local_29c = (short *)0x1;
    character->position[0] =
         DAT_00509828 * *(float *)&character->field_0x2d0 + character->position[0];
    fVar1 = DAT_00509828;
    character->field_0x14 = 7;
    *(undefined2 *)&character->field_0x16 = 10;
    character->position[2] = fVar1 * *(float *)&character->field_0x2d8 + character->position[2];
    break;
  default:
    switch(character->field_0x2) {
    case 0:
    case 4:
    case 0xe:
    case 0xf:
    case 0x10:
    case 0x11:
    case 0x12:
    case 0x13:
    case 0x19:
      *(undefined4 *)&character->field_0xb8 = 0;
      *(undefined4 *)&character->field_0xc0 = 0;
      break;
    default:
      *(float *)&character->field_0xb8 = *(float *)&character->field_0xb8 * 0.95;
      fVar1 = *(float *)&character->field_0xc0 * 0.95;
      goto LAB_000d4b10;
    case 10:
    case 0xb:
    case 0x14:
    case 0x1d:
      break;
    }
  }
  if (cVar9 < '\x05') {
LAB_000d4b69:
    local_27c = (undefined *)0x3f800000;
  }
  else if (cVar9 < '\b') {
LAB_000d4b4e:
    local_27c = (undefined *)0x3f266666;
  }
  else {
    if (cVar9 != '\b') goto LAB_000d4b69;
    local_27c = (undefined *)(1.0 - (*(float *)&character->field_0x2c8 - 10.0) * 0.2);
    if ((float)local_27c < 0.65) goto LAB_000d4b4e;
    if (1.0 < (float)local_27c) goto LAB_000d4b69;
  }
  *(undefined4 *)&character->field_0x10c = *(undefined4 *)&character->field_0x110;
  local_2ac = (byte *)0x0;
  if ((*(short *)&character->field_0x16 != -1) &&
     (sVar11 = *(short *)&character->field_0x16 + -1, *(short *)&character->field_0x16 = sVar11,
     sVar11 < 0)) {
    character->field_0x14 = 0;
    *(undefined2 *)&character->field_0x16 = 0xffff;
  }
  if (('\0' < cVar21) && (character->field_0x1c = cVar21 + -1, (char)(cVar21 + -1) < '\x01')) {
    character->field_0x1c = 0;
  }
  *(undefined4 *)&character->field_0x1b4 = 0;
  if (local_29c != (short *)0x0) goto switchD_000d4be6_caseD_6;
  switch(character->field_0x2) {
  case 0:
  case 4:
  case 0x1a:
    goto LAB_000d4c14;
  case 1:
    if ((('\x01' < (char)character->maybe_stick_hold_frames) &&
        ((char)character->maybe_stick_hold_frames < '\x05')) &&
       ('\x01' < (char)character->facing_sector)) {
      character->field_0x2 = 0x14;
      character->field_0x11 = character->facing_sector;
      *(undefined4 *)&character->field_0x138 = 0;
      FUN_000e6a60(0x204,0xffffffff,0x1000,0);
      character->field_0x14 = 4;
      *(undefined2 *)&character->field_0x16 = 0x2d;
    }
  default:
switchD_000d4be6_caseD_6:
    pbVar18 = local_2a0;
    break;
  case 2:
  case 3:
  case 5:
    if ((character->field_0x9 & 1) != 0) goto switchD_000d4be6_caseD_6;
    if (*(int *)(local_2a0 + DAT_004ea8d4 * 4 + 0x4c) != 0) {
      character->field_0x9 = character->field_0x9 | 1;
      character->field_0x2 = 1;
      if ('\0' < (char)character->maybe_stick_hold_frames) {
        character->maybe_stick_hold_frames = 100;
      }
      *(undefined4 *)&character->field_0xbc = 0;
      *(undefined4 *)&character->field_0x11c = 0;
      *(undefined4 *)&character->field_0x124 = 0x3f800000;
      FUN_000e6a60(0x203,0xffffffff,0x1000,0);
      if (character->field_0x4 == '\x01') {
        character->field_0x4 = 0;
        *(undefined2 *)&character->field_0x56 = 0;
      }
    }
    break;
  case 9:
    if (*(int *)(local_2a0 + DAT_004ea8d4 * 4 + 0x4c) != 0) {
      fVar1 = character->position[1];
      character->field_0x9 = 0;
      character->field_0x2 = 2;
      *(undefined4 *)&character->field_0xbc = 0xc0300000;
      *(undefined4 *)&character->field_0x11c = 0x41100000;
      character->position[1] = fVar1 + 3.0;
      *(undefined4 *)&character->field_0x120 = 0x3f800000;
    }
    break;
  case 0xe:
  case 0xf:
  case 0x10:
    character->field_0x13 = 6;
    if (*(int *)(local_2a0 + DAT_004ea8d4 * 4 + 0x4c) != 0) {
      character->field_0x2 = 0x11;
      *(undefined4 *)&character->field_0x11c = 0;
      *(undefined4 *)&character->field_0x138 = 0x41900000;
      FUN_000e6a60(0x202,0xffffffff,0x1000,0);
      *(undefined4 *)&character->field_0xbc = 0xbf800000;
      FUN_000e6590(3);
    }
    break;
  case 0x12:
    local_298 = *(byte **)(local_2a0 + 0x18);
    *(undefined4 *)&character->field_0x134 = *(undefined4 *)&character->field_0x138;
    if ((float)local_298 <= 0.0) {
      puVar19 = &DAT_40800000;
    }
    else {
      puVar19 = (undefined1 *)0x40400000;
    }
    fVar1 = (float)puVar19 * (float)local_298 + *(float *)&character->field_0x138;
    *(float *)&character->field_0x138 = fVar1;
    if (fVar1 < 15.0) {
      *(undefined4 *)&character->field_0x138 = 0x41700000;
    }
    if (*(float *)&character->field_0x13c <= *(float *)&character->field_0x138) {
      if ((((float)local_298 < 0.4 != ((float)local_298 == 0.4)) ||
          (0.4 < character->maybe_stick_magnitude)) || (maybe_g_level_id == 4)) {
        *(undefined4 *)&character->field_0x138 = *(undefined4 *)&character->field_0x13c;
      }
      else {
        character->field_0x2 = 0x13;
        *(undefined4 *)&character->field_0x138 = 0;
        *(undefined4 *)&character->field_0xbc = 0;
      }
    }
    if (*(int *)(local_2a0 + DAT_004ea8d4 * 4 + 0x4c) != 0) {
      local_274 = (byte *)0x0;
      fVar1 = *(float *)&character->field_0x13c - 10.0;
      local_270 = (undefined1 *)0x0;
      local_26c = (byte *)0x40200000;
      local_268 = 0;
      if (fVar1 < *(float *)&character->field_0x138 == (fVar1 == *(float *)&character->field_0x138))
      {
        character->field_0x2 = 0x11;
        *(undefined4 *)&character->field_0x11c = 0;
        *(undefined4 *)&character->field_0x138 = 0x41900000;
        FUN_000e6a60(0x202,0xffffffff,0x1000,0);
        *(undefined4 *)&character->field_0xbc = 0xbf800000;
        local_270 = (undefined1 *)0x0;
        FUN_00030770(0);
        Matrix_LoadIdentity(0);
        Matrix_RotateY(0,-character->heading);
      }
      else {
        character->field_0x9 = character->field_0x9 | 1;
        character->field_0x2 = 1;
        if ('\0' < (char)character->maybe_stick_hold_frames) {
          character->maybe_stick_hold_frames = 100;
        }
        *(undefined4 *)&character->field_0xbc = 0;
        *(undefined4 *)&character->field_0x11c = 0;
        *(undefined4 *)&character->field_0x124 = 0x3f800000;
        FUN_000e6a60(0x203,0xffffffff,0x1000,0);
        character->field_0x12 = 0;
        local_270 = (undefined1 *)0x0;
        FUN_00030770(0);
        Matrix_LoadIdentity(0);
        Matrix_RotateY(0,-character->heading);
      }
      Matrix_TransformPoint(0,&local_274,&local_274);
      FUN_0002b160();
      character->position[0] = (float)local_274 + character->position[0];
      character->position[1] = (float)local_270 + character->position[1];
      character->position[2] = (float)local_26c + character->position[2];
    }
    character->maybe_stick_magnitude = (float)local_298;
    break;
  case 0x19:
    cVar21 = *(char *)(*(int *)&character->field_0x2dc + 1);
    if (((cVar21 != '\x15') && (cVar21 != '\x13')) || (local_2a0[DAT_004eddf8 + 2] < 0x1e)) {
      character->field_0x2 = 3;
      *(undefined2 *)&character->field_0x60 = 0;
      character->field_0x9 = 0x10;
      *(undefined4 *)&character->field_0x11c = 0;
      *(undefined4 *)&character->field_0xbc = 0;
    }
    break;
  case 0x1f:
    if (character->field_0x24 != '\0') {
      *(float *)&character->field_0x64 = *(float *)&character->field_0x64 - 4.0;
    }
    if (*(float *)&character->field_0x64 < 0.0) {
      *(undefined4 *)&character->field_0x64 = 0;
    }
    goto switchD_000d4be6_caseD_6;
  case 0x20:
    if ((*(int *)(local_2a0 + DAT_004eddf8 * 4 + 0x4c) != 0) || (local_2a0[DAT_004ea8d4 + 2] != 0))
    {
      character->field_0x2 = 0;
    }
LAB_000d4c14:
    if (*(int *)(local_2a0 + DAT_004ea8d4 * 4 + 0x4c) != 0) {
      character->field_0x2 = 1;
      if ('\0' < (char)character->maybe_stick_hold_frames) {
        character->maybe_stick_hold_frames = 100;
      }
      *(undefined4 *)&character->field_0x11c = 0;
      FUN_000e6a60(0x202,0xffffffff,0x1000,0);
    }
  }
  if ((((char)character->field_0x2 < '\n') && (local_29c == (short *)0x0)) &&
     (local_284 == (byte *)0x0)) {
    if (character->field_0x4 == '\0') {
      if ((*(int *)(pbVar18 + 0x58) != 0) || (*(int *)(pbVar18 + DAT_004eddf8 * 4 + 0x4c) != 0)) {
        character->field_0x4 = 1;
        *(undefined2 *)&character->field_0x56 = 0x96;
        uVar27 = 0x207;
LAB_000d50a2:
        FUN_000e6a60(uVar27,0xffffffff,0x800,0);
      }
    }
    else {
      if (pbVar18[DAT_004eddf8 + 2] == 0) {
        *(short *)&character->field_0x56 = *(short *)&character->field_0x56 + -1;
      }
      else {
        *(undefined2 *)&character->field_0x56 = 0x96;
      }
      if ((*(int *)(pbVar18 + 0x58) != 0) || (*(short *)&character->field_0x56 < 0)) {
        character->field_0x4 = 0;
        *(undefined2 *)&character->field_0x56 = 0;
        uVar27 = 0x208;
        goto LAB_000d50a2;
      }
    }
  }
  if (character->field_0x4 == '\0') {
    if ((0.0 < *(float *)&character->field_0x1c0) &&
       (fVar1 = *(float *)&character->field_0x1c0 - 0.05, *(float *)&character->field_0x1c0 = fVar1,
       fVar1 < 0.0)) {
      *(undefined4 *)&character->field_0x1c0 = 0;
    }
  }
  else if ((*(float *)&character->field_0x1c0 < 1.0) &&
          (fVar1 = *(float *)&character->field_0x1c0 + 0.05,
          *(float *)&character->field_0x1c0 = fVar1, 1.0 < fVar1)) {
    *(undefined4 *)&character->field_0x1c0 = 0x3f800000;
  }
  if (((((char)character->field_0x2 < '\n') && (character->field_0x4 == '\x01')) &&
      (local_29c == (short *)0x0)) && (local_284 == (byte *)0x0)) {
    bVar6 = *(float *)&character->field_0x1b0 < 0.0;
    if (pbVar18[DAT_004eddf8 + 2] < 0x1e) {
      if ((bVar6) ||
         (*(undefined4 *)&character->field_0x1b4 = *(undefined4 *)&character->field_0x1b0,
         0.0 < *(float *)&character->field_0x1b0)) {
        FUN_000e6590(2);
        FUN_000d3b70(character);
      }
      goto LAB_000d5294;
    }
    if (bVar6) {
      fVar1 = DAT_001db4a4 + *(float *)&character->field_0x1b0;
      *(float *)&character->field_0x1b0 = fVar1;
      if (0.0 <= fVar1) {
        FUN_000e6a60(0x20a,2,0x1000,0);
        FUN_000a0150(maybe_g_active_slot,character,&DAT_003300e4,3,1);
        *(undefined4 *)&character->field_0x1b0 = 0x41200000;
      }
    }
    else {
      if ((*(float *)&character->field_0x1b0 == 0.0) && (0.0 < DAT_001db4a4)) {
        FUN_000e6a60(0x20a,2,0x1000,0);
        FUN_000a0150(maybe_g_active_slot,character,&DAT_003300e4,3,1);
      }
      *(float *)&character->field_0x1b0 = DAT_001db4a4 + *(float *)&character->field_0x1b0;
    }
  }
  else {
    if (0.0 < *(float *)&character->field_0x1b0) {
      FUN_000e6590(2);
      FUN_000d3b70(character);
    }
LAB_000d5294:
    FUN_0009f410(maybe_g_active_slot,character);
    *(undefined4 *)&character->field_0x1b0 = 0;
  }
  if (((char)character->field_0x2 < '\n') || (character->field_0x2 == '\x1a')) {
    local_278 = (byte *)character->heading;
    sVar11 = 0;
    if ((local_29c == (short *)0x0) && (local_2a4 == (byte *)0x0)) {
      local_280 = *(float *)(pbVar18 + 0x14);
      local_298 = *(byte **)(pbVar18 + 0x18);
    }
    else {
      local_298 = (byte *)0x0;
      local_280 = 0.0;
      *(undefined2 *)&character->field_0x5a = 0;
      character->field_0x23 = 0;
    }
    fVar26 = (float10)FUN_0009f520(0x3f59999a,DAT_001db4a4);
    character->maybe_smoothed_speed = (float)(fVar26 * (float10)character->maybe_smoothed_speed);
    fVar26 = (float10)FUN_0009f540(local_280 * local_280 + (float)local_298 * (float)local_298);
    if (fVar26 <= (float10)0.4) {
      *(short *)&character->field_0x5a = *(short *)&character->field_0x5a + 1;
      local_2b0 = (char *)0x0;
    }
    else {
      local_284 = (byte *)0x3e2aaaab;
      local_2b0 = (char *)(float)((fVar26 - (float10)0.4) * (float10)1.6666666);
      fVar26 = (float10)maybe_Math_Atan2(local_280,local_298);
      local_2ac = (byte *)(float)fVar26;
      iVar14 = FUN_000a2ab0();
      local_2a8 = (undefined1 *)(0x8000 - iVar14);
      sVar12 = FUN_00126c6c();
      sVar11 = FUN_00126c6c();
      sVar11 = sVar11 - sVar12;
      if ((character->move_substate == 1) || (local_2ac = local_284, character->move_substate == 2))
      {
        local_2ac = (byte *)0x3daaaaab;
      }
      local_2a8 = (undefined1 *)(int)sVar11;
      local_2ac = (byte *)((float)(int)local_2a8 * 9.587378e-05 * (float)local_2ac);
      fVar1 = (float)local_2ac * (float)local_27c * DAT_001db4a4;
      *(undefined2 *)&character->field_0x5a = 0;
      character->field_0x23 = 0;
      local_278 = (byte *)(fVar1 + (float)local_278);
    }
    cVar21 = character->field_0x1d;
    if (((cVar21 == '\t') && (character->field_0x2 == '\0')) && (character->move_substate == 0)) {
      fVar26 = (float10)FUN_0009f540(*(float *)&character->field_0xd0 *
                                     *(float *)&character->field_0xd0 +
                                     *(float *)&character->field_0xc8 *
                                     *(float *)&character->field_0xc8);
      if (fVar26 <= (float10)1.4) {
        if (((float10)0.6 < fVar26) && ((float)local_2b0 < 0.4)) {
          iVar14 = FUN_00126d5d();
          bVar8 = (0x32 < iVar14 % 100) + 1;
LAB_000d55b8:
          character->move_substate = bVar8;
          goto LAB_000d55bb;
        }
      }
      else if ((0.4 <= (float)local_2b0) && ((0x6000 < sVar11 || (sVar11 < -0x6000)))) {
        character->move_substate = (-1 < sVar11) + 1;
LAB_000d55bb:
        *(undefined4 *)&character->field_0x130 = 0;
      }
    }
    else if (((cVar21 == '\0') || (cVar21 == '\x01')) &&
            ((character->field_0x2 == '\0' && (character->move_substate == 0)))) {
      fVar26 = (float10)FUN_0009f540(*(float *)&character->field_0xd0 *
                                     *(float *)&character->field_0xd0 +
                                     *(float *)&character->field_0xc8 *
                                     *(float *)&character->field_0xc8);
      if ((float)local_2b0 <= 0.4) {
        if ((float10)0.75 < fVar26) {
          character->field_0x23 = 1;
        }
        if ((character->field_0x23 != '\0') && (2 < *(short *)&character->field_0x5a)) {
          iVar14 = FUN_00126d5d();
          character->field_0x23 = 0;
          bVar8 = (0x32 < iVar14 % 100) + 3;
          goto LAB_000d55b8;
        }
      }
      else if (((float10)0.6 < fVar26) && ((0x4000 < sVar11 || (sVar11 < -0x4000)))) {
        character->move_substate = (sVar11 < 0) + 5;
        goto LAB_000d55bb;
      }
    }
    cVar21 = character->field_0xa;
    if (((cVar21 == '\x02') || (cVar21 == '\x05')) || (cVar21 == '\x06')) {
      local_2b0 = (char *)0x0;
    }
    if (0.4 <= character->maybe_stick_magnitude) {
      if (((float)local_2b0 < 0.4) || ((char)character->maybe_stick_hold_frames < '\x01'))
      goto LAB_000d566d;
      bVar8 = character->maybe_stick_hold_frames + 1;
      character->maybe_stick_hold_frames = bVar8;
      if ('c' < (char)bVar8) {
        character->maybe_stick_hold_frames = 100;
      }
    }
    else if ((float)local_2b0 < 0.4) {
LAB_000d566d:
      character->maybe_stick_hold_frames = 0;
    }
    else {
      character->maybe_stick_hold_frames = 1;
      character->facing_sector = 0;
      if ((0x57ff < sVar11) || (sVar11 < -0x57ff)) {
        character->facing_sector = 2;
      }
      if ((0x37ff < sVar11) && (sVar11 < 0x5801)) {
        character->facing_sector = 4;
      }
      if ((sVar11 < -0x37ff) && (-0x5801 < sVar11)) {
        character->facing_sector = 3;
      }
      if (character->field_0x2 == '\x01') {
        local_278 = (byte *)character->heading;
      }
      character->maybe_heading_at_move_start = character->heading;
    }
    character->maybe_stick_magnitude = (float)local_2b0;
    character->heading = (float)local_278;
    puVar19 = (undefined1 *)
              (((float)local_2b0 * DAT_001db4a4 * 4.5 - character->maybe_smoothed_speed) * 0.125 *
               DAT_001db4a4 + character->maybe_smoothed_speed);
    character->maybe_smoothed_speed = (float)puVar19;
    local_2a8 = puVar19;
    fVar26 = (float10)FUN_0002c080(puVar19);
    if (fVar26 <= (float10)DAT_001db4a4) {
      fVar26 = (float10)DAT_001db4a4;
    }
    else {
      fVar26 = (float10)FUN_0002c080(puVar19);
    }
    cVar21 = character->field_0x44;
    *(float *)&character->field_0x110 =
         (float)(fVar26 * (float10)(float)local_27c + (float10)*(float *)&character->field_0x110);
    if (cVar21 == '\0') {
      cVar21 = character->field_0x45;
      if ('\0' < cVar21) {
        if (cVar21 < '\x03') {
          sVar11 = *(short *)&character->field_0x52;
          if ((sVar11 < 1) || (0x20ff < sVar11)) goto LAB_000d5796;
          sVar12 = FUN_00126c6c();
          *(short *)&character->field_0x52 = sVar11 - sVar12;
        }
        else if (cVar21 == '\x03') {
LAB_000d5796:
          character->field_0x45 = 0;
          *(undefined2 *)&character->field_0x52 = 0xffff;
        }
      }
    }
    else if (character->field_0x45 == '\0') {
      character->field_0x45 = cVar21;
      *(undefined2 *)&character->field_0x52 = 0;
      if (cVar21 == '\x02') {
        *(undefined2 *)&character->field_0x52 = 0xa00;
      }
      *(undefined4 *)&character->field_0x120 = 0;
      character->field_0x2 = 0;
      character->field_0x46 = cVar21;
    }
    else {
      if ('\0' < cVar21) {
        if (cVar21 < '\x03') {
          sVar11 = FUN_00126c6c();
          *(short *)&character->field_0x52 = *(short *)&character->field_0x52 + sVar11;
          if (0x2100 < *(short *)&character->field_0x52) {
            *(undefined2 *)&character->field_0x52 = 0xa00;
          }
        }
        else if (cVar21 == '\x03') {
          sVar11 = FUN_00126c6c();
          *(short *)&character->field_0x52 = *(short *)&character->field_0x52 + sVar11;
          if (0x1300 < *(short *)&character->field_0x52) {
            *(short *)&character->field_0x52 = *(short *)&character->field_0x52 + -0x1300;
            character->field_0x46 = 3;
            goto LAB_000d57a0;
          }
        }
      }
      character->field_0x46 = cVar21;
    }
LAB_000d57a0:
    puVar19 = &character->field_0x47;
    *puVar19 = *puVar19 + -1;
    if (*puVar19 == '\0') {
      character->field_0x47 = 0;
      character->field_0x44 = 0;
    }
  }
  else {
    character->maybe_smoothed_speed = 0.0;
    character->maybe_stick_hold_frames = 0;
    *(undefined2 *)&character->field_0x5a = 0;
    character->field_0x23 = 0;
  }
  if ((character->field_0x2 == '\x19') && ('c' < (char)character->field_0x12)) {
    if ((local_29c == (short *)0x0) && (local_2a4 == (byte *)0x0)) {
      fVar1 = *(float *)(local_2a0 + 0x14);
    }
    else {
      fVar1 = 0.0;
    }
    character->heading = character->heading - fVar1 * 10.0 * 0.017453289;
  }
  fVar1 = 0.0;
  local_2a4 = (byte *)0x0;
  if (DAT_009dd75c == 3) {
    local_2a4 = (byte *)(_DAT_009dd6a4 * -0.25);
    fVar1 = _DAT_009dd6a8 * -0.25;
  }
  local_2ac = (byte *)(fVar1 + (float)local_2ac);
  local_280 = (float)local_2a4 - *(float *)&character->field_0x114;
  local_284 = (byte *)((float)local_2ac - *(float *)&character->field_0x118);
  fVar26 = (float10)FUN_0002c080(local_2a4);
  local_2a8 = (undefined1 *)(float)fVar26;
  fVar26 = (float10)FUN_0002c080(*(undefined4 *)&character->field_0x114);
  if ((float10)(float)local_2a8 <= fVar26) {
    fVar1 = 0.25;
  }
  else {
    fVar1 = 0.5;
  }
  local_280 = local_280 * fVar1;
  fVar26 = (float10)FUN_0002c080(local_2ac);
  local_2a8 = (undefined1 *)(float)fVar26;
  fVar26 = (float10)FUN_0002c080(*(undefined4 *)&character->field_0x118);
  if ((float10)(float)local_2a8 <= fVar26) {
    fVar1 = 0.1;
  }
  else {
    fVar1 = 0.6666667;
  }
  cVar21 = character->field_0x1d;
  *(float *)&character->field_0x114 = local_280 + *(float *)&character->field_0x114;
  *(float *)&character->field_0x118 = (float)local_284 * fVar1 + *(float *)&character->field_0x118;
  switch(cVar21) {
  case '\x02':
  case '\x03':
    character->field_0x22 = 1;
    break;
  default:
    if (*(short *)&character->field_0x18 < 1) {
      character->field_0x22 = 0;
    }
    else {
      *(short *)&character->field_0x18 = *(short *)&character->field_0x18 + -1;
      character->field_0x22 = 7;
    }
    break;
  case '\x05':
  case '\x06':
    character->field_0x22 = 2;
    break;
  case '\t':
    character->field_0x22 = 4;
    break;
  case '\n':
    character->field_0x22 = 5;
    break;
  case '\v':
    character->field_0x22 = 6;
  }
  if ((cVar21 == '\x03') || (cVar21 == '\x06')) {
    character->field_0x22 = 3;
  }
  local_29c = (short *)(character->maybe_smoothed_speed / DAT_001db4a4);
  puVar2 = (&PTR_PTR_0032ff68)[(char)character->field_0x22 * 2];
  if (-1.0 <= (float)local_29c) {
    if (1.0 < (float)local_29c) {
      local_29c = (short *)0x3f800000;
    }
  }
  else {
    local_29c = (short *)0xbf800000;
  }
  iVar14 = (char)character->field_0x22 * 0x10;
  local_278 = *(byte **)(&DAT_0033002c + iVar14);
  pbVar17 = *(byte **)(&DAT_00330028 + iVar14);
  local_284 = *(byte **)(&DAT_00330034 + iVar14);
  local_280 = *(float *)(iVar14 + 0x330030);
  local_2a4 = pbVar17;
  fVar26 = (float10)FUN_0002c060((float)local_278 * *(float *)&character->field_0x10c,pbVar17);
  pbVar18 = (byte *)(float)fVar26;
  local_2b0 = (char *)(1.0 - (float)local_29c);
  local_2ac = pbVar18;
  FUN_00038160(&DAT_00756660,&DAT_00ad245c,&PTR_PTR_00b4aa30,pbVar18,local_2b0,0,0,1);
  FUN_00038160(&DAT_00756660,&DAT_00ad245c,puVar2,pbVar18,local_29c,1,0,1);
  local_298 = (byte *)((float)local_2a4 - 1.0);
  if ((float)local_298 <= (float)local_2ac) {
    DAT_0075666c = (byte *)((((float)local_284 - local_280) * ((float)local_2ac - (float)local_298)
                            + local_280) * (float)local_29c);
  }
  local_1cc = DAT_0075666c;
  fVar26 = (float10)FUN_0002c060((float)local_278 * *(float *)&character->field_0x110,pbVar17);
  pbVar18 = (byte *)(float)fVar26;
  local_2ac = pbVar18;
  FUN_00038160(&DAT_00756660,&DAT_00ad245c,&PTR_PTR_00b4aa30,pbVar18,local_2b0,0,0,1);
  FUN_00038160(&DAT_00756660,&DAT_00ad245c,puVar2,pbVar18,local_29c,1,0,1);
  if ((float)local_298 <= (float)local_2ac) {
    DAT_0075666c = (byte *)((((float)local_284 - local_280) * ((float)local_2ac - (float)local_298)
                            + local_280) * (float)local_29c);
  }
  iVar14 = 0;
  if ((character->field_0x2 != '\0') || (character->maybe_smoothed_speed <= 1.5)) goto LAB_000d5c79;
  iVar15 = FUN_00126c6c();
  iVar16 = FUN_00126c6c();
  cVar21 = character->field_0x1d;
  if (cVar21 == '\0') {
    if ((iVar15 % 0x1e < 0xf) && (0xe < iVar16 % 0x1e)) {
      iVar14 = 3;
    }
    if ((iVar15 % 0x1e < 0x10) || (0xe < iVar16 % 0x1e)) {
      if (iVar14 == 0) goto LAB_000d5c79;
    }
    else {
      iVar14 = 4;
    }
    uVar27 = 0x200;
LAB_000d5c71:
    FUN_000e6a60(uVar27,iVar14,0x800,0);
  }
  else {
    if (cVar21 == '\x02') {
      if ((iVar15 % 0x3c < 0x1e) && (0x1d < iVar16 % 0x3c)) {
        iVar14 = 3;
      }
      if ((iVar15 % 0x3c < 0x1f) || (0x1d < iVar16 % 0x3c)) {
        if (iVar14 == 0) goto LAB_000d5c79;
        uVar27 = 0x201;
      }
      else {
        iVar14 = 4;
        uVar27 = 0x201;
      }
      goto LAB_000d5c71;
    }
    if (cVar21 == '\t') {
      if ((iVar15 % 0x78 < 0x3c) && (0x3b < iVar16 % 0x78)) {
        iVar14 = 3;
      }
      if ((iVar15 % 0x78 < 0x3d) || (0x3b < iVar16 % 0x78)) {
        if (iVar14 == 0) goto LAB_000d5c79;
        uVar27 = 0x215;
      }
      else {
        iVar14 = 4;
        uVar27 = 0x215;
      }
      goto LAB_000d5c71;
    }
  }
LAB_000d5c79:
  cVar21 = character->field_0x2;
  if ((cVar21 < '\n') || (cVar21 == '\x1a')) {
LAB_000d5c94:
    if (cVar21 == '\x1b') {
LAB_000d5c98:
      local_2b0 = (char *)0x3f666666;
    }
    else if (cVar21 == '\x1c') {
      local_2b0 = (char *)0x3f6f5c29;
    }
    else if (cVar21 == '\x1e') {
LAB_000d5cc6:
      local_2b0 = (char *)0x3f4ccccd;
    }
    else if (character->field_0x1d == '\t') {
      if ((character->move_substate == 1) || (character->move_substate == 2)) goto LAB_000d5cc6;
      local_2b0 = (char *)0x3f79999a;
    }
    else {
      local_2b0 = (char *)0x3dcccccd;
    }
    local_270 = (undefined1 *)0x0;
    local_274 = (byte *)0x0;
    iVar14 = FUN_00126c6c();
    iVar15 = FUN_00126c6c();
    if (iVar14 == iVar15) {
      fVar26 = (float10)(float)local_1cc;
    }
    else {
      fVar26 = (float10)(float)local_1cc - (float10)(float)local_284 * (float10)(float)local_29c;
    }
    local_26c = (byte *)(float)((extraout_ST0 - fVar26) * extraout_ST1);
    FUN_00030770(0);
    Matrix_LoadIdentity(0);
    Matrix_RotateX(0,0x40490fd8);
    Matrix_RotateY(0,character->heading);
    Matrix_TransformPoint(0,&local_274,&local_274);
    FUN_0002b160();
    pcVar4 = local_2b0;
    fVar26 = (float10)FUN_0009f520(local_2b0,DAT_001db4a4);
    *(float *)&character->field_0xc8 = (float)(fVar26 * (float10)*(float *)&character->field_0xc8);
    fVar26 = (float10)FUN_0009f520(pcVar4,DAT_001db4a4);
    *(float *)&character->field_0xcc = (float)(fVar26 * (float10)*(float *)&character->field_0xcc);
    fVar26 = (float10)FUN_0009f520(pcVar4,DAT_001db4a4);
    fVar26 = fVar26 * (float10)*(float *)&character->field_0xd0;
    *(float *)&character->field_0xd0 = (float)fVar26;
    fVar1 = DAT_001db4a4 * *(float *)&character->field_0xc8 + (float)local_274;
    local_270 = (undefined1 *)(DAT_001db4a4 * *(float *)&character->field_0xcc + (float)local_270);
    fVar26 = fVar26 * (float10)DAT_001db4a4 + (float10)(float)local_26c;
    local_26c = (byte *)(float)fVar26;
    *(float *)&character->field_0xc8 = fVar1;
    *(undefined1 **)&character->field_0xcc = local_270;
    *(float *)&character->field_0xd0 = (float)fVar26;
    character->position[0] = fVar1 + character->position[0];
    character->position[1] = (float)local_270 + character->position[1];
    character->position[2] = (float)local_26c + character->position[2];
  }
  else {
    if (cVar21 == '\x1b') goto LAB_000d5c98;
    if ((cVar21 == '\x1c') || (cVar21 == '\x1e')) goto LAB_000d5c94;
  }
  fVar1 = 1.0;
  iVar14 = (int)(char)character->field_0x2;
  local_2a8 = (undefined1 *)(iVar14 + -1);
  local_2b0 = (char *)0x421c0000;
  switch(iVar14) {
  case 1:
    if ((character->field_0x9 & 1) == 0) goto LAB_000d5ea8;
    fVar1 = 1.75;
    break;
  case 2:
  case 3:
    if (((character->field_0x9 & 0x10) != 0) || ((character->field_0x9 & 1) != 0))
    goto LAB_000d5fd8;
    fVar1 = 0.75;
    break;
  case 4:
LAB_000d5ea8:
    fVar1 = 2.0;
    break;
  case 5:
    local_2b0 = (char *)0x41800000;
    fVar1 = 0.5;
    break;
  case 7:
  case 0xd:
  case 0x15:
  case 0x16:
    local_2b0 = (char *)0x42800000;
    fVar1 = 1.0;
    if ((*(float *)&character->field_0x11c < 5.0) ||
       (*(float *)&character->field_0x11c < 40.0 == (*(float *)&character->field_0x11c == 40.0))) {
      if ((40.0 <= *(float *)&character->field_0x11c) &&
         (*(float *)&character->field_0x11c < 60.0 != (*(float *)&character->field_0x11c == 60.0)))
      {
        character->field_0x14 = 5;
        *(undefined2 *)&character->field_0x16 = 0x14;
      }
    }
    else {
      character->field_0x14 = 2;
      *(undefined2 *)&character->field_0x16 = 1;
    }
    break;
  case 8:
  case 0x17:
  case 0x18:
    local_2b0 = (char *)0x41e80000;
    goto LAB_000d5fd8;
  case 10:
    fVar1 = 0.5;
    if ((*(float *)&character->field_0x11c < 3.0) ||
       (*(float *)&character->field_0x11c < 14.0 == (*(float *)&character->field_0x11c == 14.0))) {
      if (15.0 <= *(float *)&character->field_0x11c) {
        character->field_0x14 = 5;
        *(undefined2 *)&character->field_0x16 = 0xf;
      }
    }
    else {
      character->field_0x14 = 2;
      *(undefined2 *)&character->field_0x16 = 1;
    }
    break;
  case 0xb:
  case 0xc:
  case 0x1d:
    local_2b0 = (char *)0x42700000;
    character->field_0x14 = 10;
    *(undefined2 *)&character->field_0x16 = 1;
LAB_000d5fd8:
    fVar1 = 1.0;
  }
  fVar1 = fVar1 * (float)local_27c * DAT_001db4a4 + *(float *)&character->field_0x11c;
  *(float *)&character->field_0x11c = fVar1;
  if ((float)local_2b0 < fVar1) {
    *(char **)&character->field_0x11c = local_2b0;
  }
  switch(iVar14) {
  case 0:
  case 7:
  case 8:
  case 9:
  case 10:
  case 0xb:
  case 0xc:
  case 0x1d:
  case 0x20:
switchD_000d6019_caseD_0:
    fVar1 = *(float *)&character->field_0x120 - 0.33333334;
    *(float *)&character->field_0x120 = fVar1;
    if (fVar1 < 0.0) {
      *(undefined4 *)&character->field_0x120 = 0;
    }
    break;
  case 1:
  case 2:
  case 3:
  case 4:
  case 5:
  case 0xd:
  case 0xe:
  case 0xf:
  case 0x10:
  case 0x11:
  case 0x12:
  case 0x13:
  case 0x14:
  case 0x15:
  case 0x17:
    fVar1 = *(float *)&character->field_0x120 + 0.33333334;
    *(float *)&character->field_0x120 = fVar1;
    if (1.0 < fVar1) {
      *(undefined4 *)&character->field_0x120 = 0x3f800000;
    }
    break;
  case 6:
    if (*(float *)(&DAT_0033093c + (char)character->field_0x11 * 8) - 5.0 <
        *(float *)&character->field_0x138 !=
        (*(float *)(&DAT_0033093c + (char)character->field_0x11 * 8) - 5.0 ==
        *(float *)&character->field_0x138)) goto switchD_000d6019_caseD_0;
  }
  switch(iVar14) {
  case 0xe:
  case 0xf:
  case 0x10:
  case 0x11:
  case 0x12:
  case 0x13:
  case 0x19:
  case 0x1a:
  case 0x1b:
  case 0x1c:
  case 0x1e:
    cVar21 = character->field_0x12 + '\x19';
    character->field_0x12 = cVar21;
    if ('d' < cVar21) {
      character->field_0x12 = 100;
    }
    break;
  default:
    puVar19 = &character->field_0x12;
    *puVar19 = *puVar19 + -0x19;
    if ((char)*puVar19 < '\0') {
      character->field_0x12 = 0;
    }
  }
  if (character->field_0x2 == ' ') {
    *(short *)&character->field_0x28 = *(short *)&character->field_0x28 + 0x19;
    if (100 < *(short *)&character->field_0x28) {
      *(undefined2 *)&character->field_0x28 = 100;
    }
  }
  else {
    *(short *)&character->field_0x28 = *(short *)&character->field_0x28 + -0x19;
    if (*(short *)&character->field_0x28 < 0) {
      *(undefined2 *)&character->field_0x28 = 0;
    }
  }
  cVar21 = character->field_0x1f;
  iVar14 = (char)character->move_substate * 0xc;
  *(float *)&character->field_0x12c =
       *(float *)(&DAT_0032fe78 + cVar21 * 8) + *(float *)&character->field_0x12c;
  fVar1 = *(float *)(&DAT_0032fed8 + iVar14) + *(float *)&character->field_0x130;
  *(float *)&character->field_0x130 = fVar1;
  switch((int)(char)character->move_substate) {
  case 0:
    *(short *)&character->field_0x2a = *(short *)&character->field_0x2a + -0x19;
    if (*(short *)&character->field_0x2a < 0) {
      *(undefined2 *)&character->field_0x2a = 0;
    }
    break;
  case 1:
  case 2:
    if (*(float *)(&DAT_0032fee0 + iVar14) <= fVar1) {
      *(undefined4 *)&character->field_0x130 = *(undefined4 *)(&DAT_0032fee0 + iVar14);
    }
    if (*(float *)&character->field_0x130 < *(float *)(&DAT_0032fedc + iVar14)) {
      *(short *)&character->field_0x2a = *(short *)&character->field_0x2a + 0x19;
      if (100 < *(short *)&character->field_0x2a) {
        *(undefined2 *)&character->field_0x2a = 100;
      }
    }
    else {
      *(short *)&character->field_0x2a = *(short *)&character->field_0x2a + -0x10;
LAB_000d61db:
      if (*(short *)&character->field_0x2a < 0) {
        character->move_substate = 0;
        *(undefined2 *)&character->field_0x2a = 0;
      }
    }
    break;
  case 3:
  case 4:
    if (*(float *)(&DAT_0032fee0 + iVar14) <= fVar1) {
      *(undefined4 *)&character->field_0x130 = *(undefined4 *)(&DAT_0032fee0 + iVar14);
    }
    if (*(float *)(&DAT_0032fedc + iVar14) <= *(float *)&character->field_0x130) {
      *(short *)&character->field_0x2a = *(short *)&character->field_0x2a + -6;
      goto LAB_000d61db;
    }
    *(short *)&character->field_0x2a = *(short *)&character->field_0x2a + 10;
    if (0x28 < *(short *)&character->field_0x2a) {
      *(undefined2 *)&character->field_0x2a = 0x28;
    }
    break;
  case 5:
  case 6:
    if (*(float *)(&DAT_0032fee0 + iVar14) <= fVar1) {
      *(undefined4 *)&character->field_0x130 = *(undefined4 *)(&DAT_0032fee0 + iVar14);
    }
    if (*(float *)(&DAT_0032fedc + iVar14) <= *(float *)&character->field_0x130) {
      *(short *)&character->field_0x2a = *(short *)&character->field_0x2a + -10;
      goto LAB_000d61db;
    }
    *(short *)&character->field_0x2a = *(short *)&character->field_0x2a + 0xf;
    if (0x3c < *(short *)&character->field_0x2a) {
      *(undefined2 *)&character->field_0x2a = 0x3c;
    }
  }
  switch(local_2a8) {
  case (undefined1 *)0x0:
    if ((character->field_0x9 & 1) == 0) {
      puVar19 = (undefined1 *)0x41100000;
    }
    else {
      puVar19 = &DAT_40800000;
    }
    if ((float)puVar19 < *(float *)&character->field_0x11c !=
        ((float)puVar19 == *(float *)&character->field_0x11c)) {
      character->field_0x2 = 2;
      *(undefined4 *)&character->field_0xbc = 0xc0300000;
    }
    break;
  case (undefined1 *)0x1:
    if (20.0 <= *(float *)&character->field_0x11c) {
      *(undefined4 *)&character->field_0x11c = 0x41a00000;
    }
    fVar1 = (float)local_27c * DAT_001db4a4 * 0.3 + *(float *)&character->field_0xbc;
    *(float *)&character->field_0xbc = fVar1;
    if (0.0 < fVar1) {
      character->field_0x2 = 3;
      *(undefined2 *)&character->field_0x60 = 0;
      character->field_0x9 = character->field_0x9 & 0xef;
      *(undefined4 *)&character->field_0x98 = 0;
    }
    break;
  case (undefined1 *)0x2:
    fVar1 = *(float *)&character->field_0x124 - 1.0;
    *(float *)&character->field_0x124 = fVar1;
    if (fVar1 < 0.0) {
      *(undefined4 *)&character->field_0x124 = 0;
    }
    if ((character->field_0x9 & 0x10) == 0) {
      if (34.0 <= *(float *)&character->field_0x11c) {
        *(undefined4 *)&character->field_0x11c = 0x42080000;
      }
    }
    else if (14.0 <= *(float *)&character->field_0x11c) {
      *(undefined4 *)&character->field_0x11c = 0x41600000;
    }
    *(float *)&character->field_0xbc =
         (float)local_27c * DAT_001db4a4 * 0.3 + *(float *)&character->field_0xbc;
    if ((-1 < *(short *)&character->field_0x60) &&
       (sVar11 = *(short *)&character->field_0x60 + 1, *(short *)&character->field_0x60 = sVar11,
       10 < sVar11)) {
      FUN_000d4100(character);
      *(undefined2 *)&character->field_0x60 = 0xffff;
    }
    break;
  case (undefined1 *)0x3:
    fVar1 = *(float *)&character->field_0x11c;
    goto joined_r0x000d7136;
  case (undefined1 *)0x4:
    fVar1 = (float)local_27c * DAT_001db4a4 * 0.3 + *(float *)&character->field_0xbc;
    *(float *)&character->field_0xbc = fVar1;
    if (0.0 <= fVar1) {
      *(float *)&character->field_0x38 = *(float *)&character->field_0x38 + 1.0;
    }
    else {
      fVar1 = fVar1 * -0.16666667;
      if (0.0 <= fVar1) {
        if (1.0 < fVar1) {
          fVar1 = 1.0;
        }
      }
      else {
        fVar1 = 0.0;
      }
      *(float *)&character->field_0x11c = 9.0 - fVar1 * 9.0;
      *(float *)&character->field_0x38 = *(float *)&character->field_0x38 + 1.0;
    }
    break;
  case (undefined1 *)0x5:
    fVar1 = DAT_001db4a4 + *(float *)&character->field_0x138;
    *(float *)&character->field_0x138 = fVar1;
    if (fVar1 < *(float *)(&DAT_0033093c + (char)character->field_0x11 * 8)) break;
    character->field_0x12 = 0;
    goto LAB_000d71ed;
  case (undefined1 *)0x6:
    if (64.0 <= *(float *)&character->field_0x11c) goto LAB_000d71ed;
    break;
  case (undefined1 *)0x7:
    if (29.0 <= *(float *)&character->field_0x11c) goto LAB_000d71ed;
    break;
  case (undefined1 *)0x8:
    character->position[1] =
         ((*(float *)&character->field_0x2cc + 3.0) - character->position[1]) * 0.4 +
         character->position[1];
    break;
  case (undefined1 *)0x9:
    if (19.0 <= *(float *)&character->field_0x11c) {
      *(undefined4 *)&character->field_0x11c = 0x41980000;
    }
    *(float *)&character->field_0xbc = DAT_001db4a4 * 0.15 + *(float *)&character->field_0xbc;
    *(float *)&character->field_0xb8 = *(float *)&character->field_0xb8 * 0.97;
    *(float *)&character->field_0xc0 = *(float *)&character->field_0xc0 * 0.97;
    if (0.0 < *(float *)&character->field_0xbc) {
      *(float *)&character->field_0x64 = *(float *)&character->field_0x64 - DAT_001db4a4;
    }
    if (*(float *)&character->field_0x64 < 0.0) {
      *(undefined4 *)&character->field_0x98 = 0;
      *(undefined4 *)&character->field_0x64 = 0;
      character->field_0x2 = 3;
      *(undefined2 *)&character->field_0x60 = 0;
      character->field_0x9 = character->field_0x9 | 0x10;
      *(undefined4 *)&character->field_0x11c = 0;
      *(undefined4 *)&character->field_0xc0 = 0;
      *(undefined4 *)&character->field_0xb8 = 0;
      *(undefined4 *)&character->field_0xc8 = 0;
      *(undefined4 *)&character->field_0xcc = 0;
      *(undefined4 *)&character->field_0xd0 = 0;
      character->maybe_smoothed_speed = 0.0;
      character->field_0x1c = 0x3c;
      DAT_0062e3ac = 0xffffff9d;
    }
    break;
  case (undefined1 *)0xa:
    if (16.0 <= *(float *)&character->field_0x11c) {
      *(undefined4 *)&character->field_0x11c = 0x41800000;
    }
    *(float *)&character->field_0xbc = DAT_001db4a4 * 0.15 + *(float *)&character->field_0xbc;
    *(float *)&character->field_0xb8 = *(float *)&character->field_0xb8 * 0.95;
    *(float *)&character->field_0xc0 = *(float *)&character->field_0xc0 * 0.95;
    break;
  case (undefined1 *)0xb:
    if (59.0 <= *(float *)&character->field_0x11c) {
      *(float *)&character->field_0x11c = *(float *)&character->field_0x11c - 10.0;
    }
    *(float *)&character->field_0x13c = *(float *)&character->field_0x13c + 1.0;
    fVar1 = *(float *)&character->field_0x64 - DAT_001db4a4;
    *(float *)&character->field_0x64 = fVar1;
    if (fVar1 == 0.0) {
      *(undefined4 *)&character->field_0x98 = 0;
      character->maybe_smoothed_speed = 0.0;
      if (DAT_00509728 == 6) {
        DAT_0062e3ac = 0;
      }
      else {
        DAT_005097ec = DAT_005097ec + -1;
        if (DAT_005097ec < 0) {
          FUN_000a2450();
        }
        else {
          FUN_000c2910(*(short *)&character->field_0x5e + 0x3c);
        }
      }
    }
    break;
  case (undefined1 *)0xc:
  case (undefined1 *)0x14:
    fVar1 = *(float *)&character->field_0x124 - 0.16666667;
    *(float *)&character->field_0x124 = fVar1;
    if (fVar1 < 0.0) {
      *(undefined4 *)&character->field_0x124 = 0;
    }
    if (26.0 <= *(float *)&character->field_0x11c) {
      *(undefined4 *)&character->field_0x11c = 0x41d00000;
    }
    *(float *)&character->field_0xbc = DAT_001db4a4 * 0.15 + *(float *)&character->field_0xbc;
    break;
  case (undefined1 *)0xd:
    *(float *)&character->field_0xbc = DAT_001db4a4 * 0.3 + *(float *)&character->field_0xbc;
    fVar1 = DAT_001db4a4 + *(float *)&character->field_0x138;
    *(float *)&character->field_0x138 = fVar1;
    if (5.0 <= fVar1) {
      *(undefined2 *)&character->field_0x54 = 0x3c;
      character->field_0x2 = 0xf;
      *(undefined4 *)&character->field_0xbc = 0;
      FUN_000e6a60(0x200,0xffffffff,0x1000,0);
    }
    break;
  case (undefined1 *)0xe:
    *(undefined2 *)&character->field_0x54 = 0x1e;
    character->field_0x2 = 0x10;
    *(undefined4 *)&character->field_0x138 = 0x41400000;
    FUN_000e6a60(0x218,3,0x1000,0);
    FUN_000e6a60(0x805,0xffffffff,0x1000,0);
    break;
  case (undefined1 *)0xf:
    fVar1 = DAT_001db4a4 * 0.25 + *(float *)&character->field_0x138;
    *(float *)&character->field_0x138 = fVar1;
    if (19.0 < fVar1) {
      *(undefined4 *)&character->field_0x138 = 0x41980000;
    }
    *(float *)&character->field_0xbc = DAT_001db4a4 * 0.1 + *(float *)&character->field_0xbc;
    break;
  case (undefined1 *)0x10:
    *(float *)&character->field_0xbc = DAT_001db4a4 * 0.3 + *(float *)&character->field_0xbc;
    fVar1 = DAT_001db4a4 + *(float *)&character->field_0x138;
    *(float *)&character->field_0x138 = fVar1;
    if (29.0 <= fVar1) {
      *(undefined4 *)&character->field_0x138 = 0x41e80000;
      character->field_0x2 = 3;
      *(undefined2 *)&character->field_0x60 = 0;
      character->field_0x9 = character->field_0x9 | 0x10;
      *(undefined4 *)&character->field_0x11c = 0;
    }
    break;
  case (undefined1 *)0x11:
    fVar26 = (float10)FUN_0002c060(*(undefined4 *)&character->field_0x134,0x41e80000);
    local_2a8 = (undefined1 *)(float)fVar26;
    fVar26 = (float10)FUN_0002c060(*(undefined4 *)&character->field_0x138,0x41e80000);
    local_2ac = (byte *)(float)fVar26;
    FUN_00030770(0);
    Matrix_LoadIdentity(0);
    FUN_00038160(&DAT_00756660,&DAT_00ad245c,&PTR_PTR_00b9e0e0,local_2a8,0x3f800000,0,0,1);
    local_2a8 = DAT_00756668;
    FUN_00038160(&DAT_00756660,&DAT_00ad245c,&PTR_PTR_00b9e0e0,local_2ac,0x3f800000,0,0,1);
    iVar14 = FUN_00126c6c();
    iVar15 = FUN_00126c6c();
    if (iVar14 < iVar15) {
      fVar26 = extraout_ST0_00 - (float10)8.68;
    }
    else {
      fVar26 = extraout_ST0_00;
      if (iVar15 < iVar14) {
        fVar26 = extraout_ST0_00 + (float10)8.68;
      }
    }
    *(float *)&character->field_0xbc =
         (float)((fVar26 - (float10)(float)local_2a8) * (float10)-1.02);
    FUN_0002b160();
    break;
  case (undefined1 *)0x12:
    local_2a8 = *(undefined1 **)&character->field_0x138;
    pbVar18 = (byte *)(DAT_001db4a4 * 1.5 + *(float *)&character->field_0x138);
    *(byte **)&character->field_0x138 = pbVar18;
    if (14.0 <= (float)pbVar18) {
      *(undefined4 *)&character->field_0x138 = 0x41600000;
      character->field_0x12 = 0;
      *(undefined4 *)&character->field_0x120 = 0;
      goto LAB_000d71ed;
    }
    local_2ac = pbVar18;
    FUN_00030770(0);
    Matrix_LoadIdentity(0);
    FUN_00038160(&DAT_00756660,&DAT_00ad245c,&PTR_PTR_00ba21b0,local_2a8,0x3f800000,0,0,1);
    local_240 = DAT_00756664;
    local_23c = DAT_00756668;
    local_238 = DAT_0075666c;
    FUN_00038160(&DAT_00756660,&DAT_00ad245c,&PTR_PTR_00ba21b0,local_2ac,0x3f800000,0,0,1);
    local_274 = DAT_00756664;
    local_270 = DAT_00756668;
    local_26c = DAT_0075666c;
    FUN_0002b160();
    local_274 = (byte *)((float)local_274 - (float)local_240);
    local_270 = (undefined1 *)((float)local_270 - (float)local_23c);
    local_26c = (byte *)(((float)local_26c - (float)local_238) +
                        ((float)local_26c - (float)local_238));
    FUN_00030770(0);
    Matrix_LoadIdentity(0);
    Matrix_RotateX(0,0x40490fd8);
    Matrix_RotateZ(0,*(undefined4 *)&character->field_0x90);
    Matrix_RotateY(0,character->heading);
    Matrix_RotateX(0,*(undefined4 *)&character->field_0x88);
    Matrix_TransformPoint(0,&local_274,&local_274);
    character->position[0] = (float)local_274 + character->position[0];
    character->position[1] = (float)local_270 + character->position[1];
    character->position[2] = (float)local_26c + character->position[2];
    FUN_0002b160();
    break;
  case (undefined1 *)0x13:
    fVar1 = *(float *)(&DAT_00330938 + (char)character->field_0x11 * 8);
    if (fVar1 < *(float *)&character->field_0x138 != (fVar1 == *(float *)&character->field_0x138)) {
      *(float *)&character->field_0x138 = fVar1;
    }
    if (fVar1 <= *(float *)&character->field_0x138) {
      *(float *)&character->field_0xbc = DAT_001db4a4 * 0.3 + *(float *)&character->field_0xbc;
      *(float *)&character->field_0xb8 = *(float *)&character->field_0xb8 * 0.9;
      *(float *)&character->field_0xc0 = *(float *)&character->field_0xc0 * 0.9;
    }
    else {
      local_2a8 = *(undefined1 **)&character->field_0x138;
      *(float *)&character->field_0x138 = DAT_001db4a4 + *(float *)&character->field_0x138;
      FUN_00030770(0);
      Matrix_LoadIdentity(0);
      FUN_00038160(&DAT_00756660,&DAT_00ad245c,
                   *(undefined4 *)
                    (&DAT_00330910 +
                    ((int)(char)character->field_0x4 + (char)character->field_0x11 * 2) * 4),
                   local_2a8,0x3f800000,0,0,1);
      local_2a8 = DAT_00756668;
      local_2a4 = DAT_00756664;
      local_298 = DAT_0075666c;
      FUN_00038160(&DAT_00756660,&DAT_00ad245c,
                   *(undefined4 *)
                    (&DAT_00330910 +
                    ((int)(char)character->field_0x4 + (char)character->field_0x11 * 2) * 4),
                   *(undefined4 *)&character->field_0x138,0x3f800000,0,0,1);
      local_2ac = DAT_00756664;
      local_284 = DAT_0075666c;
      *(float *)&character->field_0xbc = -((float)DAT_00756668 - (float)local_2a8);
      FUN_0002b160();
      local_250 = (byte *)((float)local_2ac - (float)local_2a4);
      local_24c = (undefined1 *)0x0;
      local_248 = (byte *)((float)local_284 - (float)local_298);
      FUN_00030770(0);
      Matrix_LoadIdentity(0);
      Matrix_RotateX(0,0x40490fd8);
      Matrix_RotateY(0,character->heading);
      Matrix_TransformPoint(0,&local_250,&local_250);
      FUN_0002b160();
      *(byte **)&character->field_0xb8 = local_250;
      *(byte **)&character->field_0xc0 = local_248;
    }
    break;
  case (undefined1 *)0x15:
    *(undefined4 *)&character->field_0x124 = 0;
    if (58.0 <= *(float *)&character->field_0x11c) {
      character->field_0x2 = 7;
    }
    break;
  case (undefined1 *)0x16:
    fVar1 = *(float *)&character->field_0x124 - 0.16666667;
    *(float *)&character->field_0x124 = fVar1;
    if (fVar1 < 0.0) {
      *(undefined4 *)&character->field_0x124 = 0;
    }
    if (18.0 <= *(float *)&character->field_0x11c) {
      *(undefined4 *)&character->field_0x11c = 0x41900000;
    }
    fVar1 = *(float *)&character->field_0xbc * 0.95;
    *(float *)&character->field_0xbc = fVar1;
    if (fVar1 < 1.0) {
      *(undefined4 *)&character->field_0xbc = 0x3f800000;
    }
    break;
  case (undefined1 *)0x17:
    *(undefined4 *)&character->field_0x124 = 0;
    if (26.0 <= *(float *)&character->field_0x11c) {
      character->field_0x2 = 8;
    }
    break;
  case (undefined1 *)0x18:
    iVar14 = *(int *)&character->field_0x2dc;
    *(undefined4 *)&character->field_0xbc = 0;
    character->field_0x14 = 1;
    *(undefined2 *)&character->field_0x16 = 0x1e;
    *(float *)&character->field_0x138 = DAT_001db4a4 + *(float *)&character->field_0x138;
    cVar21 = *(char *)(iVar14 + 2);
    if (cVar21 == '\"') {
      local_2ac = (byte *)0x41400000;
    }
    else if (cVar21 == 'L') {
      local_2ac = (byte *)0x41366666;
    }
    iVar15 = *(char *)(iVar14 + 7) * 0x1b8;
    local_23c = (undefined1 *)((float)local_2ac + *(float *)(&DAT_00501e64 + iVar15));
    local_238 = *(byte **)(&DAT_00501e68 + iVar15);
    local_264[1] = character->position[1];
    local_264[2] = character->position[2];
    if (((cVar21 == '\"') && (*(char *)(iVar14 + 6) == '\x02')) && (*(short *)(iVar14 + 10) < 1)) {
      character->position[0] = *(float *)(&DAT_00501e60 + iVar15);
      character->position[1] = (float)local_23c;
      character->position[2] = (float)local_238;
    }
    else {
      local_294 = (byte *)(*(float *)(&DAT_00501e60 + iVar15) - character->position[0]);
      local_290 = (float)local_23c - local_264[1];
      local_28c = (byte *)((float)local_238 - local_264[2]);
      fVar26 = (float10)FUN_0009f540((float)local_294 * (float)local_294 +
                                     local_290 * local_290 + (float)local_28c * (float)local_28c);
      local_2ac = (byte *)(float)fVar26;
      if ((float10)0.0 < fVar26) {
        pbVar18 = local_28c;
        if (2.0 < (float)local_2ac) {
          fVar1 = 1.0 / (float)local_2ac + 1.0 / (float)local_2ac;
          local_294 = (byte *)((float)local_294 * fVar1);
          local_290 = local_290 * fVar1;
          pbVar18 = (byte *)(fVar1 * (float)local_28c);
        }
        character->position[0] = (float)local_294 + character->position[0];
        character->position[1] = local_290 + character->position[1];
        character->position[2] = (float)pbVar18 + character->position[2];
      }
    }
    break;
  case (undefined1 *)0x19:
    *(undefined4 *)&character->field_0xbc = 0;
    character->field_0x14 = 1;
    *(undefined2 *)&character->field_0x16 = 0x1e;
    *(float *)&character->field_0x138 = DAT_001db4a4 + *(float *)&character->field_0x138;
    break;
  case (undefined1 *)0x1a:
    *(undefined4 *)&character->field_0xbc = 0;
    character->field_0x14 = 2;
    *(undefined2 *)&character->field_0x16 = 0x1e;
    fVar1 = DAT_001db4a4 + *(float *)&character->field_0x138;
    *(float *)&character->field_0x138 = fVar1;
joined_r0x000d7136:
    if (39.0 <= fVar1) {
LAB_000d71ed:
      character->field_0x2 = 0;
    }
    break;
  case (undefined1 *)0x1b:
    *(undefined4 *)&character->field_0xbc = 0;
    character->field_0x14 = 2;
    *(undefined2 *)&character->field_0x16 = 0x1e;
    fVar1 = DAT_001db4a4 + *(float *)&character->field_0x138;
    *(float *)&character->field_0x138 = fVar1;
    if (54.0 <= fVar1) goto LAB_000d71ed;
    break;
  case (undefined1 *)0x1c:
    if (0.0 <= *(float *)&character->field_0xbc) {
      if (*(float *)&character->field_0x64 <= 0.0) {
        if (*(float *)&character->field_0x64 == 0.0) {
          uVar27 = FUN_000d44b0(character,0x101e,0);
          FUN_00020270(uVar27);
        }
        *(float *)&character->field_0xbc = DAT_001db4a4 * 0.025 + *(float *)&character->field_0xbc;
        fVar1 = *(float *)&character->field_0x64 - DAT_001db4a4;
        *(float *)&character->field_0x64 = fVar1;
        if (fVar1 == -60.0) {
          *(undefined4 *)&character->field_0x98 = 0;
          character->maybe_smoothed_speed = 0.0;
          if (DAT_00509728 == 6) {
            DAT_0062e3ac = 0;
            local_230 = 1.4013e-45;
          }
          else {
            DAT_005097ec = DAT_005097ec + -1;
            if (-1 < DAT_005097ec) {
              FUN_000c2910(*(short *)&character->field_0x5e + 0x3c);
              goto LAB_000d6900;
            }
            FUN_000a2450();
            local_230 = 1.4013e-45;
          }
        }
        else {
LAB_000d6900:
          local_230 = 1.4013e-45;
        }
      }
      else {
        local_230 = 1.4013e-45;
        *(float *)&character->field_0x64 = *(float *)&character->field_0x64 - DAT_001db4a4;
      }
    }
    else {
      local_230 = 1.4013e-45;
      *(float *)&character->field_0xb8 = *(float *)&character->field_0xb8 * 0.95;
      *(float *)&character->field_0xc0 = *(float *)&character->field_0xc0 * 0.95;
      *(float *)&character->field_0xbc = DAT_001db4a4 * 0.15 + *(float *)&character->field_0xbc;
    }
    break;
  case (undefined1 *)0x1d:
    *(undefined4 *)&character->field_0xbc = 0;
    character->field_0x14 = 2;
    *(undefined2 *)&character->field_0x16 = 0x1e;
    fVar1 = DAT_001db4a4 + *(float *)&character->field_0x138;
    *(float *)&character->field_0x138 = fVar1;
    if (49.0 <= fVar1) {
      *(undefined4 *)&character->field_0x138 = 0x42440000;
      goto LAB_000d71ed;
    }
    break;
  case (undefined1 *)0x1e:
    if (*(float *)&character->field_0x64 < 0.0 == (*(float *)&character->field_0x64 == 0.0)) {
      fVar1 = character->heading + 1.2566369;
      character->heading = fVar1;
      if (6.283184 <= fVar1) {
        character->heading = fVar1 - 6.283184;
      }
      fVar1 = *(float *)&character->field_0x64 - 1.0;
      *(float *)&character->field_0x64 = fVar1;
      if (fVar1 < 0.0 != (fVar1 == 0.0)) {
        *(undefined4 *)&character->field_0x64 = 0;
      }
    }
    else {
      character->field_0x2 = 3;
      *(undefined2 *)&character->field_0x60 = 0;
    }
    break;
  case (undefined1 *)0x1f:
    if (*(short *)&character->field_0x2c == -1) {
      if (((-1 < cVar21) && (cVar21 < '\b')) &&
         (*(float *)(&DAT_0032fe7c + cVar21 * 8) < *(float *)&character->field_0x12c !=
          (*(float *)(&DAT_0032fe7c + cVar21 * 8) == *(float *)&character->field_0x12c)))
      goto LAB_000d71ed;
    }
    else {
      sVar11 = *(short *)&character->field_0x2c + -1;
      *(short *)&character->field_0x2c = sVar11;
      if (sVar11 < 0) {
        *(undefined2 *)&character->field_0x2c = 0;
        goto LAB_000d71ed;
      }
    }
  }
  cVar21 = character->field_0x2;
  if ((cVar21 != '\r') && (cVar21 != '\x1d')) {
    fVar1 = 80.0;
    switch(maybe_g_level_id) {
    case 0x13:
      fVar1 = -550.0;
      break;
    case 0x1c:
    case 0x1d:
    case 0x1e:
      fVar1 = -15.0;
      break;
    case 0x1f:
      fVar1 = 0.0;
    }
    if (fVar1 < character->position[1]) {
      if (cVar21 != '\x15') {
        *(undefined4 *)&character->field_0x11c = 0;
        *(undefined4 *)&character->field_0x120 = 0x3f800000;
      }
      if ((DAT_00509728 != 7) || (character != (Character *)&maybe_g_second_character)) {
        if ((int)(maybe_g_level_id + ((int)maybe_g_level_id >> 0x1f & 3U)) >> 2 == 7) {
          local_264[0] = character->position[0];
          *(undefined4 *)&character->field_0xbc = 0xc0000000;
          character->position[0] = local_264[0];
          *(undefined2 *)&character->field_0x18 = 0;
          *(undefined4 *)&character->field_0x11c = 0;
          fVar1 = character->position[1];
          *(undefined4 *)&character->field_0xb8 = 0;
          *(undefined4 *)&character->field_0xc0 = 0;
          character->position[1] = *(float *)&character->field_0xbc + fVar1;
          local_264[2] = character->position[2];
          character->position[2] = local_264[2];
          character->field_0x2 = 0x1d;
          *(undefined4 *)&character->field_0x64 = 0x41f00000;
          local_264[1] = character->position[1] - 7.5;
          FUN_000d4420(character,5,local_264);
        }
        else {
          character->field_0x2 = 0xd;
          uVar27 = FUN_000d44b0(character,0x101e,0);
          FUN_00020270(uVar27);
          *(undefined4 *)&character->field_0x64 = 0x42700000;
        }
      }
    }
  }
  *(short *)&character->field_0x5e = *(short *)&character->field_0x5e + 1;
  if (4.0 < *(float *)&character->field_0xbc) {
    *(undefined1 **)&character->field_0xbc = &DAT_40800000;
  }
  cVar21 = character->field_0x2;
  if (cVar21 != '\f') {
    character->position[0] =
         DAT_001db4a4 * *(float *)&character->field_0xb8 + character->position[0];
    character->position[1] =
         DAT_001db4a4 * *(float *)&character->field_0xbc + character->position[1];
    character->position[2] =
         DAT_001db4a4 * *(float *)&character->field_0xc0 + character->position[2];
  }
  pfVar22 = character->position;
  fVar26 = (float10)FUN_000d45a0(character->position[0],character->position[1],
                                 character->position[2],&local_2a8,&local_2ac);
  local_2b0 = (char *)(float)fVar26;
  if ((float10)0.0 <= fVar26) {
    if ((float)local_2b0 == 0.0) {
      iVar14 = FUN_000f0070(pfVar22,&local_2b0);
      if (iVar14 == 0) {
        if (character->field_0x2 == '\t') {
          character->field_0x2 = 3;
          *(undefined2 *)&character->field_0x60 = 0;
          character->field_0x9 = 0x10;
          *(undefined4 *)&character->field_0x11c = 0;
          *(undefined4 *)&character->field_0xbc = 0;
        }
        *(undefined4 *)&character->field_0x2c8 = 0;
        character->field_0x1d = 0;
      }
      else {
        iVar14 = FUN_000ec2c0(iVar14);
        iVar15 = FUN_000ec2b0();
        iVar15 = iVar15 + iVar14 * 0x9c;
        fVar26 = (float10)FUN_0009f540(*(float *)(iVar15 + 0x94) * *(float *)(iVar15 + 0x94) +
                                       *(float *)(iVar15 + 0x8c) * *(float *)(iVar15 + 0x8c));
        local_2a8 = (undefined1 *)(float)fVar26;
        fVar1 = character->position[1] - (float)local_2b0;
        *(float *)&character->field_0x2c8 = fVar1;
        if (fVar1 < 0.0) {
          *(undefined4 *)&character->field_0x2c8 = 0;
        }
        cVar21 = character->field_0x2;
        if (cVar21 == '\t') {
          if (fVar1 < -5.0 != (fVar1 == -5.0)) {
            character->field_0x2 = 3;
            *(undefined2 *)&character->field_0x60 = 0;
            character->field_0x9 = 0x10;
            *(undefined4 *)&character->field_0x11c = 0;
            *(undefined4 *)&character->field_0xbc = 0;
          }
        }
        else if ((fVar1 < 2.0 == (fVar1 == 2.0)) && (cVar21 != '\x12')) {
          if ((float)local_2a8 < 1.0) {
            *(char **)&character->field_0x2cc = local_2b0;
            character->field_0x1d = 2;
          }
          else {
            character->field_0x1d = 3;
            *(float *)&character->field_0x2cc = (float)local_2b0 + 2.0;
            if ((0.0 <= *(float *)&character->field_0xbc) && ((cVar21 < '\n' || ('\r' < cVar21)))) {
              character->field_0x2 = 9;
              *(undefined4 *)&character->field_0xbc = 0;
              *(undefined4 *)&character->field_0x120 = 0;
            }
          }
          *(undefined4 *)&character->field_0x2d0 = *(undefined4 *)(iVar15 + 0x8c);
          *(undefined4 *)&character->field_0x2d4 = *(undefined4 *)(iVar15 + 0x90);
          *(undefined4 *)&character->field_0x2d8 = *(undefined4 *)(iVar15 + 0x94);
        }
        else {
          character->field_0x1d = 0;
        }
      }
    }
  }
  else {
    fVar1 = character->position[1] - (float)local_2b0;
    *(float *)&character->field_0x2c8 = fVar1;
    if (fVar1 < 0.0) {
      *(undefined4 *)&character->field_0x2c8 = 0;
    }
    if (cVar21 == '\t') {
      if (fVar1 < -5.0 != (fVar1 == -5.0)) {
        character->field_0x2 = 3;
        *(undefined2 *)&character->field_0x60 = 0;
        character->field_0x9 = 0x10;
        *(undefined4 *)&character->field_0x11c = 0;
        *(undefined4 *)&character->field_0xbc = 0;
      }
    }
    else if ((fVar1 < 2.0 == (fVar1 == 2.0)) && (cVar21 != '\x12')) {
      character->field_0x1d = 3;
      *(float *)&character->field_0x2cc = (float)local_2b0 + 2.0;
      if ((0.0 <= *(float *)&character->field_0xbc) && ((cVar21 < '\n' || ('\r' < cVar21)))) {
        character->field_0x2 = 9;
        *(undefined4 *)&character->field_0xbc = 0;
        *(undefined4 *)&character->field_0x120 = 0;
      }
      *(undefined1 **)&character->field_0x2d0 = local_2a8;
      *(undefined4 *)&character->field_0x2d4 = 0;
      *(byte **)&character->field_0x2d8 = local_2ac;
    }
    else {
      character->field_0x1d = 0;
    }
    if (character->field_0x2 == '\t') {
      character->field_0x14 = 9;
      *(undefined2 *)&character->field_0x16 = 0x14;
    }
  }
  if ((int)(maybe_g_level_id + ((int)maybe_g_level_id >> 0x1f & 3U)) >> 2 == 2) {
    *(undefined4 *)&character->field_0x2cc = 0;
    FUN_000261b0(0);
    local_264[0] = *pfVar22;
    local_264[1] = character->position[1] - 5.0;
    local_264[2] = character->position[2];
    local_258 = &DAT_40800000;
    iVar14 = FUN_000c44d0(local_264,7,local_1d4,&local_240,&local_298,&local_2ac,&local_294,
                          local_1e8,&local_2a4,5);
    if ((((iVar14 != 0) && (local_2ac == (byte *)0xff)) && (0.0 < DAT_00509828)) &&
       (local_2a4 != (byte *)0x0)) {
      FUN_0009f540((float)local_294 * (float)local_294 + ((float)local_28c + local_290) * local_290)
      ;
      fVar26 = (float10)FUN_0002c080(local_290);
      local_284 = (byte *)(float)fVar26;
      fVar26 = (float10)FUN_0002c080(local_28c);
      local_2a8 = (undefined1 *)(float)fVar26;
      fVar26 = (float10)FUN_0002c080(local_294);
      if (fVar26 + (float10)(float)local_2a8 < (float10)(float)local_284) {
        if (('\r' < (char)character->field_0x2) && ((char)character->field_0x2 < '\x12')) {
          character->field_0x9 = character->field_0x9 | 0x10;
          *(undefined4 *)&character->field_0x11c = 0;
        }
        if (local_204 != 7) {
          *(undefined4 *)&character->field_0x13c = 0;
        }
        character->field_0x1d = 7;
        *(byte **)&character->field_0x2d0 = local_294;
        *(float *)&character->field_0x2d4 = local_290;
        *(byte **)&character->field_0x2d8 = local_28c;
      }
    }
    if ((character->field_0x1d == '\a') || (character->field_0x1d == '\x04')) {
      *(float *)&character->field_0x13c = *(float *)&character->field_0x13c + 2.0;
    }
    local_21c = *pfVar22;
    local_214 = character->position[2];
    local_218 = character->position[1] - 10.0;
    local_210 = (byte *)0x0;
    local_20c = (undefined1 *)0x41200000;
    local_208 = 0.0;
    iVar14 = FUN_000c4d40(&local_21c,local_1d4,&local_240,&local_298,&local_2ac,&local_294,local_1e8
                          ,&local_2a4,1);
    if ((iVar14 != 0) && (local_2ac == (byte *)0xff)) {
      *(float *)&character->field_0x2cc = local_1d4[1];
      if (local_2a4 == (byte *)0x0) {
        character->field_0x1d = 5;
        *(undefined4 *)&character->field_0x2d8 = 0;
        *(undefined4 *)&character->field_0x2d4 = 0;
        *(undefined4 *)&character->field_0x2d0 = 0;
      }
      else {
        fVar26 = (float10)FUN_0009f540((float)local_294 * (float)local_294 +
                                       local_290 * local_290 + (float)local_28c * (float)local_28c);
        local_280 = (float)fVar26;
        fVar26 = (float10)FUN_0002c080(local_290);
        local_284 = (byte *)(float)fVar26;
        fVar26 = (float10)FUN_0002c080(local_28c);
        local_2a8 = (undefined1 *)(float)fVar26;
        fVar26 = (float10)FUN_0002c080(local_294);
        if ((float10)(float)local_284 <= fVar26 + (float10)(float)local_2a8) {
          if (local_280 < 1.0) {
            character->field_0x1d = 5;
          }
          else {
            character->field_0x1d = 6;
          }
          *(byte **)&character->field_0x2d0 = local_294;
          *(float *)&character->field_0x2d4 = local_290;
          *(byte **)&character->field_0x2d8 = local_28c;
        }
      }
    }
    FUN_000261b0(1);
    if (character->field_0x1d == '\x06') {
      character->field_0x14 = 9;
      *(undefined2 *)&character->field_0x16 = 0x14;
    }
  }
  if (((int)(maybe_g_level_id + ((int)maybe_g_level_id >> 0x1f & 3U)) >> 2 == 7) &&
     (character->field_0x44 == '\0')) {
    local_1c4[0] = *pfVar22;
    local_1c4[2] = character->position[2];
    local_1c4[1] = character->position[1] - 5.0;
    iVar15 = 0;
    local_1b8 = (byte *)0x0;
    local_1b4 = (undefined1 *)0x41200000;
    local_1b0 = 0.0;
    iVar14 = FUN_000c4d40(local_1c4,local_1d4,&local_250,&local_2a8,&local_2ac,0,0,0,1);
    if ((iVar14 != 0) && (local_2ac == (byte *)0xff0000)) {
      iVar15 = 1;
    }
    fVar26 = (float10)FUN_0009f540(*(float *)&character->field_0xd0 *
                                   *(float *)&character->field_0xd0 +
                                   *(float *)&character->field_0xc8 *
                                   *(float *)&character->field_0xc8);
    if (fVar26 <= (float10)2.25) {
      if (iVar15 != 0) goto LAB_000d7a06;
    }
    else {
      iVar15 = 2;
LAB_000d7a06:
      if (character->field_0x2 == '\0') {
        if (iVar15 == 2) {
          iVar14 = FUN_00126d5d();
          character->field_0x2 = (0x32 < iVar14 % 100) + '\x1b';
          FUN_000e6a60(0x216,0xffffffff,0x1000,0);
          *(undefined4 *)&character->field_0x138 = 0;
          FUN_000e6a60(0x810,0xffffffff,0x1000,0);
        }
        else {
          character->field_0x2 = 0x1a;
          FUN_000e6a60(0x80a,0xffffffff,0x1000,0);
        }
      }
      if (character->field_0x2 == '\x1a') {
        fVar26 = (float10)FUN_0002c080(local_250);
        if (fVar26 < (float10)1.0 != (fVar26 == (float10)1.0)) {
          *(float *)&character->field_0xc8 =
               (float)local_250 * 0.4 + *(float *)&character->field_0xc8;
        }
        fVar26 = (float10)FUN_0002c080(local_248);
        if (fVar26 < (float10)1.0 != (fVar26 == (float10)1.0)) {
          *(float *)&character->field_0xd0 =
               (float)local_248 * 0.4 + *(float *)&character->field_0xd0;
        }
      }
    }
    cVar21 = character->field_0x2;
    if ((((cVar21 == '\0') || (cVar21 == '\x1a')) || (cVar21 == '\x1b')) ||
       ((cVar21 == '\x1c' || (cVar21 == '\x1e')))) {
      character->field_0x1d = 9;
    }
    local_270 = (undefined1 *)0x0;
    local_274 = (byte *)0x0;
    local_26c = (byte *)0x40a00000;
    FUN_00030770(0);
    Matrix_LoadIdentity(0);
    Matrix_RotateX(0,0x40490fd8);
    Matrix_RotateY(0,character->heading);
    Matrix_TransformPoint(0,&local_274,&local_274);
    FUN_0002b160();
    local_1c4[0] = *pfVar22;
    local_1c4[1] = character->position[1] - 5.0;
    local_1c4[2] = character->position[2];
    local_1b8 = local_274;
    local_1b4 = local_270;
    local_1b0 = (float)local_26c;
    iVar14 = FUN_000c4d40(local_1c4,local_1d4,&local_250,&local_2a8,&local_2ac,0,0,0,1);
    if ((((iVar14 != 0) && (fVar26 = (float10)FUN_0002c080(local_24c), fVar26 < (float10)0.2)) &&
        ((character->field_0x2 == '\0' || (character->field_0x2 == '\x1a')))) &&
       (fVar26 = (float10)FUN_0009f540(*(float *)&character->field_0xd0 *
                                       *(float *)&character->field_0xd0 +
                                       *(float *)&character->field_0xc8 *
                                       *(float *)&character->field_0xc8), (float10)1.5 < fVar26)) {
      character->field_0x2 = 0x1e;
      *(undefined4 *)&character->field_0x138 = 0;
      FUN_000e6a60(0x217,0xffffffff,0x1000,0);
    }
  }
  if (maybe_g_level_id == 0x27) {
    if (character->field_0x44 == '\0') {
      local_21c = *pfVar22;
      local_214 = character->position[2];
      local_218 = character->position[1] - 5.0;
      local_210 = (byte *)0x0;
      local_20c = (undefined1 *)0x41200000;
      local_208 = 0.0;
      FUN_000c4d40(&local_21c,local_1c4,local_264,&local_1a8,&local_254,0,0,0,1);
      iVar14 = FUN_000b3d90(0);
      if ((iVar14 == 0) || (*(short *)(iVar14 + 0x62) == 0)) {
        if (character->field_0x2 == '\x1a') {
          character->field_0x2 = 1;
          if ('\0' < (char)character->maybe_stick_hold_frames) {
            character->maybe_stick_hold_frames = 100;
          }
          *(undefined4 *)&character->field_0x11c = 0;
        }
      }
      else {
        fVar26 = (float10)FUN_0009f540(*(float *)&character->field_0xd0 *
                                       *(float *)&character->field_0xd0 +
                                       *(float *)&character->field_0xc8 *
                                       *(float *)&character->field_0xc8);
        if ((float10)2.25 < fVar26) {
          if (character->field_0x2 == '\0') {
            iVar14 = FUN_00126d5d();
            character->field_0x2 = (0x32 < iVar14 % 100) + '\x1b';
            FUN_000e6a60(0x216,0xffffffff,0x1000,0);
            *(undefined4 *)&character->field_0x138 = 0;
            FUN_000e6a60(0x810,0xffffffff,0x1000,0);
          }
          if (character->field_0x2 == '\x1a') {
            fVar26 = (float10)FUN_0002c080(local_264[0]);
            if (fVar26 < (float10)1.0 != (fVar26 == (float10)1.0)) {
              *pfVar22 = local_264[0] + local_264[0] + *pfVar22;
            }
            fVar26 = (float10)FUN_0002c080(local_264[2]);
            if (fVar26 < (float10)1.0 != (fVar26 == (float10)1.0)) {
              character->position[2] = local_264[2] + local_264[2] + character->position[2];
            }
          }
        }
        cVar21 = character->field_0x2;
        if ((((cVar21 == '\0') || (cVar21 == '\x1a')) || (cVar21 == '\x1b')) || (cVar21 == '\x1c'))
        {
          character->field_0x1d = 9;
        }
      }
      goto LAB_000d7dcb;
    }
  }
  else {
LAB_000d7dcb:
    if ((maybe_g_level_id == 0xc) && (character->field_0x44 == '\0')) {
      local_21c = *pfVar22;
      local_214 = character->position[2];
      local_218 = character->position[1] - 5.0;
      local_210 = (byte *)0x0;
      local_20c = (undefined1 *)0x41200000;
      local_208 = 0.0;
      iVar14 = FUN_000c4d40(&local_21c,local_1c4,local_264,&local_254,&local_2a8,0,0,0,1);
      if ((iVar14 == 0) || (local_2a8 != (undefined1 *)0xff0000)) {
        if (character->field_0x2 == '\x1a') {
          character->field_0x2 = 3;
          *(undefined2 *)&character->field_0x60 = 0;
          character->field_0x9 = character->field_0x9 | 0x10;
          *(undefined4 *)&character->field_0x11c = 0;
        }
      }
      else {
        if ((char)character->field_0x2 < '\t') {
          character->field_0x2 = 0x1a;
          FUN_000e6a60(0x80a,0xffffffff,0x1000,0);
        }
        if (character->field_0x2 == '\x1a') {
          fVar26 = (float10)FUN_0002c080(local_264[0]);
          if (fVar26 < (float10)1.0 != (fVar26 == (float10)1.0)) {
            *pfVar22 = local_264[0] + local_264[0] + *pfVar22;
          }
          fVar26 = (float10)FUN_0002c080(local_264[2]);
          if (fVar26 < (float10)1.0 != (fVar26 == (float10)1.0)) {
            character->position[2] = local_264[2] + local_264[2] + character->position[2];
          }
          character->position[1] = character->position[1] + 2.0;
        }
      }
    }
  }
  if (local_230 == 0.0) {
    cVar21 = character->field_0x2;
    iVar14 = 0;
    local_2a8 = (undefined1 *)0x0;
    local_27c = (undefined *)0x0;
    local_2a0 = (byte *)0x0;
    local_29c = (short *)0x0;
    local_2b0 = (char *)0x40a00000;
    if ((cVar21 == '\x12') || (cVar21 == '\x13')) {
      local_2ac = (byte *)0x3fc00000;
    }
    else if (cVar21 == '\v') {
      local_2b0 = (char *)0x40d00000;
      local_2ac = (byte *)0x40c00000;
    }
    else {
      local_2ac = &DAT_40800000;
    }
    pbVar18 = local_2ac;
    local_2a4 = (byte *)(character->position[1] - (float)local_2b0);
    pbVar17 = (byte *)FUN_000c4620(character->position[0],local_2a4,character->position[2],
                                   character->position[0],local_2a4,character->position[2],local_2ac
                                   ,&local_294,7,&local_284,&local_230,local_1e8,6);
    local_278 = pbVar17;
    if (pbVar17 != (byte *)0x0) {
      local_1fc = (undefined1 *)(local_290 + (float)local_2b0);
      local_200 = local_294;
      local_2a4 = (byte *)((float)local_1fc - (float)local_2b0);
      local_1f8 = local_28c;
      iVar14 = FUN_000c4620(local_294,local_2a4,local_28c,local_294,local_2a4,local_28c,pbVar18,
                            &local_294,7,&local_1a4,&local_1a8,local_1d4,6);
      if (iVar14 != 0) {
        local_1fc = (undefined1 *)(local_290 + (float)local_2b0);
        local_200 = local_294;
        local_1f8 = local_28c;
      }
    }
    if (((int)(maybe_g_level_id + ((int)maybe_g_level_id >> 0x1f & 3U)) >> 2 == 4) &&
       (pbVar17 != (byte *)0x0)) {
      if (iVar14 != 0) {
        if (0.0 < DAT_00509780) {
          if (((local_284 != (byte *)0x0) && ((*local_284 & 1) != 0)) && ((*local_284 & 0x40) == 0))
          {
            local_2a0 = *(byte **)(local_284 + 4);
          }
          if (((local_1a4 != (byte *)0x0) && ((*local_1a4 & 1) != 0)) && ((*local_1a4 & 0x40) == 0))
          {
            local_29c = *(short **)(local_1a4 + 4);
          }
          if ((((local_2a0 != (byte *)0x0) && (local_29c != (short *)0x0)) &&
              ((local_2a0 != (byte *)local_29c &&
               ((pbVar17 = local_278, *(short *)local_2a0 == 0x28 && (*local_29c == 0x28)))))) &&
             (((local_1e8[1] < -0.8 && (0.4 <= local_1d4[1])) ||
              ((local_1d4[1] < -0.8 && (0.4 <= local_1e8[1])))))) {
            local_27c = (undefined *)0x2;
          }
        }
        goto LAB_000d8173;
      }
    }
    else {
LAB_000d8173:
      if (iVar14 != 0) {
        local_284 = local_1a4;
        local_230 = local_1a8;
        local_278 = (byte *)iVar14;
        FUN_0002b2c0(local_1e8,local_1d4);
        pbVar17 = (byte *)iVar14;
      }
    }
    if (((((pbVar17 != (byte *)0x0) && (local_284 != (byte *)0x0)) && ((*local_284 & 2) != 0)) &&
        (cVar21 = *(char *)(*(int *)(local_284 + 4) + 2), '8' < cVar21)) &&
       ((cVar21 < '<' || (cVar21 == 'N')))) {
      local_2a8 = (undefined1 *)0x1;
      local_200 = (byte *)(((float)local_200 - character->position[0]) * 0.3 +
                          character->position[0]);
      local_1fc = (undefined1 *)
                  (((float)local_1fc - character->position[1]) * 0.3 + character->position[1]);
      local_1f8 = (byte *)(((float)local_1f8 - character->position[2]) * 0.3 +
                          character->position[2]);
    }
    local_2a4 = (byte *)(character->position[1] - (float)local_2b0);
    pbVar17 = (byte *)FUN_000c4620(character->position[0],local_2a4,character->position[2],
                                   character->position[0],local_2a4,character->position[2],pbVar18,
                                   &local_294,7,&local_298,&local_280,&local_240,1);
    if (pbVar17 != (byte *)0x0) {
      local_228 = local_290 + (float)local_2b0;
      local_224 = local_28c;
      local_22c = local_294;
      if ((int)(maybe_g_level_id + ((int)maybe_g_level_id >> 0x1f & 3U)) >> 2 == 8) {
        if (((local_298 != (byte *)0x0) && ((*local_298 & 1) != 0)) && ((*local_298 & 0x40) == 0)) {
          local_2a0 = *(byte **)(local_298 + 4);
        }
        if (local_2a0 != (byte *)0x0) {
          if (maybe_g_level_id == 0x20) {
            if ((*(short *)local_2a0 == 0x3c) && (*(float *)((int)local_2a0 + 0x38) == 0.0)) {
LAB_000d82f5:
              if ((DAT_00509828 != 0.0) && (*(float *)((int)local_2a0 + 8) != 0.0)) {
                local_27c = local_27c + 1;
              }
            }
          }
          else if ((maybe_g_level_id == 0x21) && (*(short *)local_2a0 == 0x43c)) goto LAB_000d82f5;
        }
      }
      local_2a4 = (byte *)(local_228 - (float)local_2b0);
      iVar14 = FUN_000c4620(local_294,local_2a4,local_28c,local_294,local_2a4,local_28c,pbVar18,
                            &local_294,7,&local_2ac,&local_254,local_1c4,1);
      if (iVar14 != 0) {
        local_228 = local_290 + (float)local_2b0;
        local_224 = local_28c;
        local_22c = local_294;
        if ((int)(maybe_g_level_id + ((int)maybe_g_level_id >> 0x1f & 3U)) >> 2 == 8) {
          if (((local_2ac != (byte *)0x0) && ((*local_2ac & 1) != 0)) && ((*local_2ac & 0x40) == 0))
          {
            local_29c = *(short **)(local_2ac + 4);
          }
          if (local_29c != (short *)0x0) {
            if (maybe_g_level_id == 0x20) {
              if ((*local_29c == 0x3c) && (*(float *)(local_29c + 0x1c) == 0.0)) {
LAB_000d83f2:
                if ((DAT_00509828 != 0.0) && (*(float *)(local_29c + 4) != 0.0)) {
                  local_27c = local_27c + 1;
                }
              }
            }
            else if ((maybe_g_level_id == 0x21) && (*local_29c == 0x43c)) goto LAB_000d83f2;
          }
        }
        local_298 = local_2ac;
        local_280 = local_254;
        FUN_0002b2c0(&local_240,local_1c4);
        pbVar17 = (byte *)iVar14;
      }
    }
    pbVar18 = local_278;
    if ((int)(maybe_g_level_id + ((int)maybe_g_level_id >> 0x1f & 3U)) >> 2 == 4) {
      if (pbVar17 != (byte *)0x0) {
        if (((local_278 != (byte *)0x0) && (0.0 < DAT_00509780)) && (local_27c == (undefined *)0x0))
        {
          if (((local_284 != (byte *)0x0) && ((*local_284 & 1) != 0)) && ((*local_284 & 0x40) == 0))
          {
            local_29c = *(short **)(local_284 + 4);
          }
          if (((local_29c != (short *)0x0) && (*local_29c == 0x28)) &&
             (((float)local_23c < -0.8 && (0.4 <= local_1e8[1])))) {
            local_27c = (undefined *)0x2;
          }
        }
        goto LAB_000d84d2;
      }
LAB_000d84d6:
      local_298 = local_284;
      local_280 = local_230;
      FUN_0002b2c0(&local_240,local_1e8);
      FUN_0002b2c0(&local_22c,&local_200);
      pbVar17 = pbVar18;
    }
    else {
LAB_000d84d2:
      if (pbVar17 == (byte *)0x0) goto LAB_000d84d6;
      if ((local_278 != (byte *)0x0) && (local_2a8 == (undefined1 *)0x0)) {
        local_22c = (byte *)((float)local_200 * 0.4 + (float)local_22c * 0.6);
        local_228 = (float)local_1fc * 0.4 + local_228 * 0.6;
        local_224 = (byte *)((float)local_1f8 * 0.4 + (float)local_224 * 0.6);
      }
    }
    if (pbVar17 != (byte *)0x0) {
      character->position[0] = (float)local_22c;
      cVar21 = character->field_0x2;
      character->position[1] = local_228;
      character->position[2] = (float)local_224;
      if (((cVar21 != '\v') && (cVar21 != '\n')) && (cVar21 != '\x1d')) {
        if (local_280 == 2.3509528e-38) {
          if (((local_298 == (byte *)0x0) || ((*local_298 & 1) == 0)) || ((*local_298 & 0x40) == 0))
          {
            local_250 = local_240;
            local_24c = local_23c;
            local_248 = local_238;
          }
          else {
            local_250 = (byte *)0x0;
            local_24c = (undefined1 *)0xbf800000;
            local_248 = (byte *)0x0;
          }
          FUN_000d3370(character,&local_250,0x40200000);
          if ((character->field_0x2 == '\v') && (*(float *)&character->field_0x11c == 0.0)) {
            character->position[0] = *(float *)&character->field_0xb8 + character->position[0];
            character->position[1] = *(float *)&character->field_0xbc + character->position[1];
            character->position[2] = *(float *)&character->field_0xc0 + character->position[2];
          }
        }
        else if ((local_27c == (undefined *)0x2) && (local_2a0 != (byte *)local_29c)) {
          local_274 = (byte *)0x0;
          if (maybe_g_level_id == 0x20) {
LAB_000d86e5:
            local_26c = (byte *)0x0;
            local_270 = (undefined1 *)0xbf800000;
          }
          else if (maybe_g_level_id == 0x21) {
            local_270 = (undefined1 *)0x0;
            local_26c = (byte *)0xbf800000;
          }
          else {
            if (maybe_g_level_id != 0x22) goto LAB_000d86e5;
            local_270 = (undefined1 *)0x0;
            local_26c = (byte *)0x3f800000;
          }
          if (((char)character->field_0x1c < '\x01') && (DAT_00509728 != 6)) {
            FUN_000d3370(character,&local_274,0x40200000);
            if ((character->field_0x2 == '\v') && (*(float *)&character->field_0x11c == 0.0)) {
              character->position[0] = *(float *)&character->field_0xb8 + character->position[0];
              character->position[1] = *(float *)&character->field_0xbc + character->position[1];
              character->position[2] = *(float *)&character->field_0xc0 + character->position[2];
            }
          }
          else {
            character->position[0] = *(float *)&character->field_0x78;
            character->field_0x2 = 2;
            *(undefined4 *)&character->field_0x11c = 0;
            *(undefined4 *)&character->field_0xb8 = 0;
            character->position[1] = (float)local_270 * 5.0 + *(float *)&character->field_0x7c;
            character->position[2] = (float)local_26c * 5.0 + *(float *)&character->field_0x80;
            *(float *)&character->field_0xbc = (float)local_270 * 2.5;
            *(float *)&character->field_0xc0 = (float)local_26c * 2.5;
          }
        }
      }
      if (((DAT_00509828 != 0.0) && (character->field_0x2 != '\v')) &&
         ((character->field_0x2 != '\n' &&
          ((((local_298 != (byte *)0x0 && ((*local_298 & 1) != 0)) && ((*local_298 & 0x40) == 0)) &&
           ((puVar3 = *(ushort **)(local_298 + 4), puVar3 != (ushort *)0x0 &&
            (local_280 == 9.14768e-41)))))))) {
        if (((*puVar3 & 0xff) == 5) || ((*puVar3 & 0xff) == 0x40)) {
          local_264[0] = *(float *)(puVar3 + 8);
          local_264[1] = *(float *)(puVar3 + 10) - 4.0;
          local_264[2] = *(float *)(puVar3 + 0xc);
          FUN_000d3530(character,local_264,0x40200000);
          if ((character->field_0x2 == '\v') && (*(float *)&character->field_0x11c == 0.0)) {
            character->position[0] = *(float *)&character->field_0xb8 + character->position[0];
            character->position[1] = *(float *)&character->field_0xbc + character->position[1];
            character->position[2] = *(float *)&character->field_0xc0 + character->position[2];
          }
          if (local_280 != 9.14768e-41) goto LAB_000d8989;
        }
        if ((char)*puVar3 == '\a') {
          local_264[0] = *(float *)(puVar3 + 8);
          local_264[1] = *(float *)(puVar3 + 10) - 4.0;
          local_264[2] = *(float *)(puVar3 + 0xc);
          FUN_000d3530(character,local_264,0x40200000);
          if ((character->field_0x2 == '\v') && (*(float *)&character->field_0x11c == 0.0)) {
            character->position[0] = *(float *)&character->field_0xb8 + character->position[0];
            character->position[1] = *(float *)&character->field_0xbc + character->position[1];
            character->position[2] = *(float *)&character->field_0xc0 + character->position[2];
          }
          if (local_280 != 9.14768e-41) goto LAB_000d8989;
        }
        if ((char)*puVar3 == '?') {
          local_264[0] = *(float *)(puVar3 + 8);
          local_264[1] = *(float *)(puVar3 + 10) - 4.0;
          local_264[2] = *(float *)(puVar3 + 0xc);
          FUN_000d3530(character,local_264,0x40200000);
          if ((character->field_0x2 == '\v') && (*(float *)&character->field_0x11c == 0.0)) {
            character->position[0] = *(float *)&character->field_0xb8 + character->position[0];
            character->position[1] = *(float *)&character->field_0xbc + character->position[1];
            character->position[2] = *(float *)&character->field_0xc0 + character->position[2];
          }
        }
      }
LAB_000d8989:
      if ((((0.4 < character->maybe_smoothed_speed) && (character->field_0x1d != '\a')) &&
          (character->field_0x1d != '\x04')) &&
         (((cVar21 = character->field_0x2, cVar21 == '\x02' || (cVar21 == '\x03')) ||
          (cVar21 == '\x05')))) {
        local_274 = (byte *)0x0;
        local_270 = (undefined1 *)0x0;
        local_26c = (byte *)0x40a00000;
        local_268 = 0;
        FUN_00030770(0);
        Matrix_LoadIdentity(0);
        Matrix_RotateX(0,0x40490fd8);
        Matrix_RotateZ(0,*(undefined4 *)&character->field_0x90);
        Matrix_RotateY(0,character->heading);
        Matrix_RotateX(0,*(undefined4 *)&character->field_0x88);
        Matrix_TransformPoint(0,&local_274,&local_274);
        FUN_0002b160();
        local_218 = character->position[1] - 5.0;
        local_21c = character->position[0];
        local_214 = character->position[2];
        local_210 = local_274;
        local_20c = local_270;
        local_208 = (float)local_26c;
        iVar14 = FUN_000c4d40(&local_21c,&local_250,local_264,&local_29c,&local_27c,0,0,&local_2ac,0
                             );
        if (iVar14 != 0) {
          if (((local_2ac != (byte *)0x0) && ((*local_2ac & 1) != 0)) &&
             (((*local_2ac & 0x40) == 0 &&
              (pcVar4 = *(char **)(local_2ac + 4), pcVar4 != (char *)0x0)))) {
            cVar21 = *pcVar4;
            if ((cVar21 == '\x1f') || (cVar21 == '+')) {
              local_2a4 = (byte *)0x0;
            }
            else {
              if (cVar21 != '.') goto LAB_000d8c7f;
              local_2a4 = (byte *)0x2;
            }
            if (local_27c == (undefined *)0xff00) {
              local_2a8 = *(undefined1 **)(pcVar4 + 8);
              fVar26 = (float10)maybe_Math_Atan2(local_264[0],local_264[2]);
              local_278 = (byte *)((float)(int)local_2a4 * 4.5 +
                                  ((*(float *)(pcVar4 + 0x14) - character->position[1]) - 1.5));
              if ((float)local_278 < 0.0) {
                local_278 = (byte *)0x0;
              }
              fVar1 = (float)local_278 * 3.2222223;
              local_2a8 = (undefined1 *)((float)local_2a8 * 14.5 + 2.0);
              if ((fVar1 < (float)local_2a8 - 15.0) && (15.0 < fVar1)) {
                *(float *)&character->field_0x138 = fVar1;
                *(undefined1 **)&character->field_0x13c = local_2a8;
                character->heading = (float)fVar26;
                local_2a4 = (byte *)((float)local_250 - *(float *)(pcVar4 + 0x10));
                local_2b0 = (char *)((float)local_248 - *(float *)(pcVar4 + 0x18));
                fVar26 = (float10)FUN_0009f540((float)local_2a4 * (float)local_2a4 +
                                               (float)local_2b0 * (float)local_2b0);
                if ((float10)1.0 < fVar26) {
                  local_250 = (byte *)(float)((float10)(float)local_2a4 * ((float10)1.0 / fVar26) +
                                             (float10)*(float *)(pcVar4 + 0x10));
                  local_248 = (byte *)(float)((float10)(float)local_2b0 * ((float10)1.0 / fVar26) +
                                             (float10)*(float *)(pcVar4 + 0x18));
                }
                character->field_0x2 = 0x12;
                *(undefined4 *)&character->field_0xb8 = 0;
                *(undefined4 *)&character->field_0xbc = 0;
                *(undefined4 *)&character->field_0xc0 = 0;
                character->position[0] = local_264[0] * 1.5 + (float)local_250;
                character->position[2] = local_264[2] * 1.5 + (float)local_248;
                if ((float)local_278 == 0.0) {
                  character->position[1] = *(float *)(pcVar4 + 0x14);
                }
                character->field_0x4 = 0;
                *(undefined2 *)&character->field_0x56 = 0;
              }
              goto LAB_000d8ce1;
            }
          }
LAB_000d8c7f:
          if (((character->field_0x2 == '\x03') && ((character->field_0x9 & 1) != 0)) &&
             (character->field_0x4 == '\0')) {
            local_218 = character->position[1] + 5.0;
            iVar14 = FUN_000c4d40(&local_21c,&local_250,local_264,&local_29c,0,0,0,0,0);
            if (iVar14 != 0) {
              character->field_0x2 = 0xe;
              *(undefined4 *)&character->field_0x138 = 0;
            }
          }
        }
      }
    }
LAB_000d8ce1:
    cVar21 = character->field_0x2;
    local_2a0 = (byte *)0x0;
    local_298 = (byte *)0x0;
    local_278 = (byte *)0x0;
    local_2b0 = (char *)0x0;
    local_29c = (short *)0x0;
    if (((cVar21 == '\x1a') || (cVar21 == '\x1b')) || ((cVar21 == '\x1c' || (cVar21 == '\x1e')))) {
      local_2a4 = (byte *)0x40400000;
      local_2ac = (byte *)0xbf000000;
    }
    else {
      local_2a4 = (byte *)0x3fc00000;
      if (local_204 == 1) {
        local_2ac = (byte *)0x0;
      }
      else {
        local_2ac = (byte *)0xbf4ccccd;
      }
    }
    FUN_00030770(0);
    Matrix_LoadIdentity(0);
    Matrix_Translate(0,character->position[0],character->position[1],character->position[2]);
    Matrix_RotateX(0,0x40490fd8);
    Matrix_RotateY(0,character->heading);
    iVar14 = 0;
    do {
      Matrix_TransformPoint(0,(int)local_40 + iVar14,&DAT_003308d0 + iVar14);
      iVar14 = iVar14 + 0x10;
    } while (iVar14 < 0x40);
    FUN_0002b160();
    iVar14 = 0;
    local_284 = (byte *)0xc61c3c00;
    ppbVar24 = &local_198;
    local_280 = 0.0;
    do {
      fVar1 = *(float *)((int)local_40 + iVar14 + 4);
      pbVar18 = *(byte **)((int)local_40 + iVar14);
      *ppbVar24 = *(byte **)((int)local_40 + iVar14 + 8);
      ppbVar24[-1] = (byte *)(fVar1 - 5.0);
      ppbVar24[-2] = pbVar18;
      ppbVar24[1] = (byte *)0x0;
      ppbVar24[3] = (byte *)0x0;
      pfVar22 = (float *)((int)local_1c4 + (int)local_280);
      ppbVar24[2] = (byte *)0x41200000;
      pbVar18 = (byte *)FUN_000c4d40(ppbVar24 + -2,local_c0 + iVar14,local_140 + iVar14,pfVar22,
                                     (int)local_264 + (int)local_280,local_80 + iVar14,
                                     local_100 + iVar14,(int)local_1d4 + (int)local_280);
      *(byte **)((int)local_1e8 + (int)local_280) = pbVar18;
      if (pbVar18 != (byte *)0x0) {
        if ((float)local_2ac <= *(float *)((int)afStack_13c + iVar14)) {
          if ((local_2a0 == (byte *)0x0) && ((float)local_284 < *pfVar22)) {
            local_284 = (byte *)*pfVar22;
            local_298 = pbVar18;
            FUN_0002b2e0(&local_294,local_c0 + iVar14);
            FUN_0002b2e0(&local_200,local_140 + iVar14);
            fVar1 = local_280;
            local_27c = *(undefined **)((int)local_264 + (int)local_280);
            FUN_0002b2e0(&local_274,local_80 + iVar14);
            FUN_0002b2e0(&local_250,local_100 + iVar14);
            local_278 = *(byte **)((int)local_1d4 + (int)fVar1);
          }
        }
        else if ((local_2a0 == (byte *)0x0) || ((float)local_284 < *pfVar22)) {
          local_284 = (byte *)*pfVar22;
          local_298 = (byte *)0x0;
          local_2a0 = pbVar18;
          FUN_0002b2e0(&local_294,local_c0 + iVar14);
          FUN_0002b2e0(&local_200,local_140 + iVar14);
          fVar1 = local_280;
          local_27c = *(undefined **)((int)local_264 + (int)local_280);
          FUN_0002b2e0(&local_274,local_80 + iVar14);
          FUN_0002b2e0(&local_250,local_100 + iVar14);
          local_278 = *(byte **)((int)local_1d4 + (int)fVar1);
        }
        local_29c = (short *)((int)local_29c + 1);
      }
      iVar14 = iVar14 + 0x10;
      local_280 = (float)((int)local_280 + 4);
      ppbVar24 = ppbVar24 + 6;
    } while (iVar14 < 0x40);
    if (local_2a0 == (byte *)0x0) {
      if (((local_298 != (byte *)0x0) && ((float)local_200 != 0.0)) && ((float)local_1f8 != 0.0)) {
        local_230 = 5.0;
        local_2a8 = (undefined1 *)0x40c00000;
        if (character->field_0x2 != '\v') {
          local_2a8 = &DAT_40800000;
        }
        if ((((maybe_g_level_id == 0x20) && (local_278 != (byte *)0x0)) &&
            (((*local_278 & 1) != 0 &&
             (((*local_278 & 0x40) == 0 && (*(short **)(local_278 + 4) != (short *)0x0)))))) &&
           ((sVar11 = **(short **)(local_278 + 4), sVar11 == 0x13c || (sVar11 == 0x23c)))) {
          local_230 = 0.1;
        }
        local_22c = local_200;
        local_228 = 0.0;
        local_224 = local_1f8;
        FUN_0002b420(&local_22c);
        local_22c = (byte *)((float)local_22c * (float)local_2a8 * 1.25);
        local_198 = local_28c;
        local_1a0 = local_294;
        local_190 = local_228;
        local_224 = (byte *)((float)local_224 * (float)local_2a8 * 1.25);
        local_19c = local_290 - local_230;
        local_194 = local_22c;
        local_18c = local_224;
        iVar14 = FUN_000c4d40(&local_1a0,local_c0,local_140,local_1c4,local_264,local_80,local_100,
                              local_1d4,0);
        if (iVar14 != 0) {
          local_2a0 = local_298;
          goto LAB_000d9153;
        }
      }
LAB_000d917f:
      character->field_0x51 = 0;
    }
    else {
LAB_000d9153:
      if ((local_290 <= character->position[1] - 2.5) || (*(float *)&character->field_0xbc < 0.0))
      goto LAB_000d917f;
      character->field_0x51 = character->field_0x51 + '\x01';
    }
    if (((local_278 != (byte *)0x0) && ((*local_278 & 1) != 0)) && ((*local_278 & 0x40) == 0)) {
      local_2b0 = *(char **)(local_278 + 4);
    }
    *(undefined4 *)&character->field_0x1c4 = 0;
    _DAT_004eddf0 = local_290 - character->position[1];
    *(undefined4 *)&character->field_0x1c8 = 0;
    switch(character->field_0x2) {
    case 0:
    case 4:
    case 7:
    case 8:
    case 0x16:
    case 0x18:
    case 0x1a:
    case 0x1b:
    case 0x1c:
    case 0x1e:
      if (local_204 == 1) {
        character->position[0] = (float)local_274 + character->position[0];
        character->position[1] = (float)local_270 + character->position[1];
        character->position[2] = (float)local_26c + character->position[2];
        if (local_2a0 == (byte *)0x0) goto switchD_000d91cf_caseD_1;
        character->position[1] = local_290;
        *(byte **)&character->field_0x1c4 = local_2a0;
      }
      else {
        if (local_2a0 != (byte *)0x0) {
          if ((character->position[1] - 2.5 < local_290) &&
             (local_290 < (float)local_2a4 + character->position[1])) goto LAB_000d96e9;
          if (local_290 <= character->position[1] + 0.2) goto switchD_000d91cf_caseD_1;
        }
        character->field_0x2 = 3;
        *(undefined2 *)&character->field_0x60 = 0;
        character->field_0x9 = 0x10;
        *(undefined4 *)&character->field_0x11c = 0;
        *(undefined4 *)&character->field_0xbc = 0;
        *(byte **)&character->field_0x1c4 = local_2a0;
      }
      break;
    case 1:
    case 6:
switchD_000d91cf_caseD_1:
      *(byte **)&character->field_0x1c4 = local_2a0;
      break;
    case 3:
    case 0xe:
    case 0xf:
    case 0x10:
    case 0x11:
      bVar6 = false;
      if ((local_2a0 != (byte *)0x0) && (local_290 < character->position[1])) {
        bVar6 = true;
      }
      if (('\n' < (char)character->field_0x51) || (bVar6)) {
        character->field_0x2 = 4;
        *(undefined4 *)&character->field_0x11c = 0x42080000;
LAB_000d96df:
        *(undefined4 *)&character->field_0xbc = 0;
        character->field_0x9 = 0;
LAB_000d96e9:
        character->position[1] = local_290;
        goto switchD_000d91cf_caseD_1;
      }
      break;
    case 5:
      bVar6 = false;
      if (((0.0 < *(float *)&character->field_0xbc) && (local_2a0 != (byte *)0x0)) &&
         (local_290 < character->position[1])) {
        bVar6 = true;
      }
      if (('\n' < (char)character->field_0x51) || (bVar6)) {
        character->field_0x2 = 4;
        *(undefined4 *)&character->field_0x11c = 0x42080000;
        *(undefined4 *)&character->field_0xbc = 0;
        character->position[1] = local_290;
        character->field_0x9 = 0;
        *(byte **)&character->field_0x1c4 = local_2a0;
      }
      break;
    case 0xb:
      fVar1 = *(float *)&character->field_0x64 - DAT_001db4a4;
      *(float *)&character->field_0x64 = fVar1;
      if ((fVar1 < 0.0) || ((local_2a0 != (byte *)0x0 && (local_290 < character->position[1])))) {
        character->field_0x2 = 0xc;
        *(undefined4 *)&character->field_0x64 = 0x42700000;
        *(undefined4 *)&character->field_0x11c = 0x41880000;
        *(undefined4 *)&character->field_0xbc = 0;
        character->position[1] = local_290;
        character->field_0x9 = 0;
        *(byte **)&character->field_0x1c4 = local_2a0;
        *(undefined4 *)&character->field_0xc0 = 0;
        *(undefined4 *)&character->field_0xb8 = 0;
        *(undefined4 *)&character->field_0xc8 = 0;
        *(undefined4 *)&character->field_0xcc = 0;
        *(undefined4 *)&character->field_0xd0 = 0;
        uVar27 = FUN_000d44b0(character,0x301d,0);
        FUN_00020270(uVar27);
        FUN_000e6a60(0x206,0xffffffff,0x1000,0);
        _DAT_0046ddec = 1;
        FUN_000e6a60(0x801,0xffffffff,0x1000,0);
      }
      break;
    case 0xc:
      if (((local_2a0 == (byte *)0x0) || (local_290 <= character->position[1] - 1.0)) ||
         (character->position[1] + 1.5 <= local_290)) goto switchD_000d91cf_caseD_1;
      character->position[1] = local_290;
      *(byte **)&character->field_0x1c4 = local_2a0;
      break;
    case 0xd:
      if ((0.0 <= *(float *)&character->field_0x64) &&
         (fVar1 = *(float *)&character->field_0x64 - 1.0, *(float *)&character->field_0x64 = fVar1,
         fVar1 == 0.0)) {
        if (DAT_00509728 == 6) {
          DAT_0062e3ac = 0;
        }
        else {
          DAT_005097ec = DAT_005097ec + -1;
          if (DAT_005097ec < 0) {
            FUN_000a2450();
          }
          else {
            iVar14 = (int)*(short *)&character->field_0x5e;
            if (maybe_g_level_id == 0x27) {
              iVar14 = iVar14 * 2;
            }
            FUN_000c2910(iVar14 + 0x3c);
          }
        }
      }
      break;
    case 0x14:
      if (('\n' < (char)character->field_0x51) ||
         (((local_2a0 != (byte *)0x0 && (local_290 < character->position[1])) &&
          (10.0 < *(float *)&character->field_0x138)))) {
        fVar1 = *(float *)(&DAT_00330938 + (char)character->field_0x11 * 8);
        character->field_0x2 = 6;
        character->field_0x9 = 0;
        *(undefined4 *)&character->field_0xc0 = 0;
        *(undefined4 *)&character->field_0xbc = 0;
        *(float *)&character->field_0x138 = fVar1 + 1.0;
        *(undefined4 *)&character->field_0xb8 = 0;
        character->position[1] = local_290;
      }
      break;
    case 0x15:
      if (('\n' < (char)character->field_0x51) ||
         ((local_2a0 != (byte *)0x0 && (local_290 < character->position[1])))) {
        character->field_0x2 = 0x16;
        *(undefined4 *)&character->field_0x11c = 0x41d80000;
        *(undefined4 *)&character->field_0xbc = 0;
        character->position[1] = local_290;
        character->field_0x9 = 0;
        *(byte **)&character->field_0x1c4 = local_2a0;
      }
      local_21c = character->position[0];
      local_214 = character->position[2];
      local_218 = character->position[1] - 5.0;
      local_210 = (byte *)0x0;
      local_20c = (undefined1 *)0x42700000;
      local_208 = 0.0;
      iVar14 = FUN_000c4d40(&local_21c,local_1e8,&local_240,&local_254,0,0,0,0,0);
      if ((((iVar14 != 0) && (character->position[1] + 50.0 < local_1e8[1])) &&
          ((float)local_23c < -0.8)) && (iVar14 = FUN_00126d5d(), iVar14 % 100 < 0x15)) {
        character->field_0x2 = 0x17;
        *(undefined4 *)&character->field_0x11c = 0;
      }
      break;
    case 0x17:
      if (('\n' < (char)character->field_0x51) ||
         ((local_2a0 != (byte *)0x0 && (local_290 < character->position[1])))) {
        character->field_0x2 = 0x18;
        *(undefined4 *)&character->field_0x11c = 0x41900000;
        goto LAB_000d96df;
      }
    }
    if (((('\r' < (char)character->field_0x2) && ((char)character->field_0x2 < '\x11')) &&
        (local_2a0 != (byte *)0x0)) && (local_290 < character->position[1] + 5.0)) {
      character->field_0x2 = 3;
      *(undefined2 *)&character->field_0x60 = 0;
      character->field_0x9 = character->field_0x9 | 0x10;
      *(undefined4 *)&character->field_0x11c = 0;
      FUN_000e6590(3);
    }
    if (*(int *)&character->field_0x1c4 != 0) {
      if (local_278 != (byte *)0x0) {
        local_278[3] = (char)local_1f0 + 1;
        if ((*local_278 & 2) != 0) {
          local_1ac = *(int *)(local_278 + 4);
        }
      }
      if (local_2b0 != (char *)0x0) {
        if ((*local_2b0 == '\n') && (local_27c == (undefined *)0xff00)) {
          local_22c = (byte *)0x0;
          local_228 = 0.0;
          local_224 = (byte *)0x3f400000;
          local_220 = 0;
          FUN_00030770(0);
          Matrix_LoadIdentity(0);
          Matrix_RotateX(0,0x40490fd8);
          pcVar4 = local_2b0;
          Matrix_RotateZ(0,*(undefined4 *)(local_2b0 + 0x38));
          Matrix_RotateY(0,-*(float *)(pcVar4 + 0x34));
          Matrix_RotateX(0,*(undefined4 *)(pcVar4 + 0x30));
          Matrix_TransformPoint(0,&local_22c,&local_22c);
          FUN_0002b160();
          local_274 = (byte *)((float)local_22c * DAT_00509828 + (float)local_274);
          local_270 = (undefined1 *)(local_228 * DAT_00509828 + (float)local_270);
          local_26c = (byte *)((float)local_224 * DAT_00509828 + (float)local_26c);
        }
        *(char **)&character->field_0x1c8 = local_2b0;
      }
      if (local_204 != 1) {
        character->position[0] = (float)local_274 + character->position[0];
        if (character->position[1] != local_290) {
          character->position[1] = (float)local_270 + character->position[1];
        }
        character->position[2] = (float)local_26c + character->position[2];
      }
      character->heading = (float)local_24c + character->heading;
    }
    if ((local_2a0 != (byte *)0x0) && (*(int *)&character->field_0x1c4 != 0)) {
      if ((local_27c == (undefined *)0xffff00) &&
         ((character->field_0x2 != '\v' && (character->field_0x2 != '\n')))) {
        if (((local_278 == (byte *)0x0) || ((*local_278 & 1) == 0)) || ((*local_278 & 0x40) == 0)) {
          local_240 = local_200;
          local_23c = local_1fc;
          local_238 = local_1f8;
        }
        else {
          local_240 = (byte *)0x0;
          local_23c = (undefined1 *)0xbf800000;
          local_238 = (byte *)0x0;
        }
        FUN_000d3370(character,&local_240,0x40200000);
        if ((character->field_0x2 == '\v') && (*(float *)&character->field_0x11c == 0.0)) {
          character->position[0] = *(float *)&character->field_0xb8 + character->position[0];
          character->position[1] = *(float *)&character->field_0xbc + character->position[1];
          character->position[2] = *(float *)&character->field_0xc0 + character->position[2];
        }
      }
      else if ((*(int *)&character->field_0x1c4 != 0) &&
              ((local_27c == &DAT_00ff00ff && (character->field_0x2 != '\v')))) {
        local_1e8[0] = character->position[0];
        *(undefined4 *)&character->field_0xbc = 0xc0000000;
        character->position[0] = local_1e8[0];
        character->position[1] = *(float *)&character->field_0xbc + character->position[1];
        character->field_0x2 = 0x1d;
        local_1e8[2] = character->position[2];
        *(undefined2 *)&character->field_0x18 = 0;
        character->position[2] = local_1e8[2];
        *(undefined4 *)&character->field_0x11c = 0;
        *(undefined4 *)&character->field_0x64 = 0x41f00000;
        *(undefined4 *)&character->field_0xb8 = 0;
        local_1e8[1] = character->position[1];
        *(undefined4 *)&character->field_0xc0 = 0;
        local_1e8[1] = local_1e8[1] - 7.5;
        FUN_000d4420(character,5,local_1e8);
      }
    }
    if ((character->field_0x2 == '\0') && (local_29c != (short *)0x4)) {
      cVar21 = character->field_0x8;
      cVar9 = cVar21 + '\f';
      character->field_0x14 = 7;
      *(undefined2 *)&character->field_0x16 = 0xf;
      character->field_0x8 = cVar9;
      if ('d' < cVar9) {
        if (cVar21 < 'd') {
          FUN_000e6a60(0x804,0xffffffff,0x1000,0);
        }
        character->field_0x8 = 100;
      }
    }
    else {
      puVar19 = &character->field_0x8;
      *puVar19 = *puVar19 + -0xc;
      if ((char)*puVar19 < '\0') {
        character->field_0x8 = 0;
      }
    }
  }
  fVar1 = character->position[1];
  fVar5 = character->position[2];
  *(float *)&character->field_0x78 = character->position[0];
  *(float *)&character->field_0x7c = fVar1;
  *(float *)&character->field_0x80 = fVar5;
  character->field_0x21 = 0;
  if (character->field_0x2 != '\x19') {
    if (character->field_0x4 == '\x01') {
      pfVar22 = (float *)0x0;
      local_294 = (byte *)0x0;
      local_290 = 0.0;
      local_28c = &DAT_3f800000;
      local_288 = 0;
      iVar14 = 0;
      iVar15 = 0;
      local_254 = 0.0;
      local_2b0 = (char *)0x0;
      FUN_00030770(0);
      Matrix_LoadIdentity(0);
      Matrix_RotateX(0,0x40490fd8);
      Matrix_RotateZ(0,*(undefined4 *)&character->field_0x90);
      Matrix_RotateY(0,character->heading);
      Matrix_RotateX(0,*(undefined4 *)&character->field_0x88);
      Matrix_TransformPoint(0,&local_294,&local_294);
      FUN_0002b160();
      FUN_0002b2e0(&local_240,character->position);
      local_23c = (undefined1 *)((float)local_23c - 4.0);
      if ((((0.0 < *(float *)&character->field_0x1b8) &&
           (iVar16 = *(int *)&character->field_0x170, iVar16 != 0)) &&
          (character->field_0x174 == '\0')) &&
         ((*(char *)(iVar16 + 1) < '\x05' && ('\0' < *(char *)(iVar16 + 1))))) goto LAB_000d9b41;
      if ((char)character->field_0x175 < '\x01') {
LAB_000d9e22:
        if (iVar14 == 0) {
          switch(character->field_0x2) {
          case 2:
          case 3:
          case 5:
          case 0x14:
          case 0x15:
            break;
          default:
            iVar14 = FUN_000c5290(&local_240,0x41f00000,&local_294,0x3e333333,1);
            if ((iVar14 != 0) ||
               (iVar14 = FUN_000c5290(&local_240,0x41f00000,&local_294,0x3e333333,2), iVar14 != 0))
            goto LAB_000d9e92;
          }
switchD_000d9e39_caseD_2:
          fVar26 = (float10)local_254;
          goto LAB_000da09d;
        }
LAB_000d9e92:
        if ((local_1ac != 0) && (local_1ac == iVar14)) {
LAB_000da097:
          iVar14 = 0;
          goto switchD_000d9e39_caseD_2;
        }
        if (iVar14 == 0) goto switchD_000d9e39_caseD_2;
        cVar21 = *(char *)(iVar14 + 2);
        if (((((cVar21 == '\x10') && (character->field_0xb != '\n')) &&
             (character->field_0xb != '\a')) ||
            (((cVar21 == '*' && (character->field_0xb != '\b')) && (character->field_0xb != '\a'))))
           || (((cVar21 == '+' && (character->field_0xb != '\t')) && (character->field_0xb != '\a'))
              )) goto LAB_000da097;
        local_274 = (byte *)0xc0000000;
        local_270 = &DAT_40800000;
        local_26c = (byte *)0x0;
        local_268 = 0;
        FUN_00030770(0);
        Matrix_LoadIdentity(0);
        Matrix_Translate(0,character->position[0],character->position[1],character->position[2]);
        Matrix_RotateX(0,0x40490fd8);
        Matrix_RotateZ(0,*(undefined4 *)&character->field_0x90);
        Matrix_RotateY(0,character->heading);
        Matrix_RotateX(0,*(undefined4 *)&character->field_0x88);
        Matrix_RotateY(0,character->aim_yaw);
        Matrix_RotateX(0,character->aim_pitch);
        Matrix_TransformPoint(0,&local_274,&local_274);
        FUN_0002b160();
        local_294 = (byte *)(*(float *)(iVar14 + 0xc) - (float)local_274);
        local_290 = *(float *)(iVar14 + 0x10) - (float)local_270;
        local_28c = (byte *)(*(float *)(iVar14 + 0x14) - (float)local_26c);
        FUN_00030770(0);
        Matrix_LoadIdentity(0);
        Matrix_RotateX(0,-*(float *)&character->field_0x88);
        Matrix_RotateY(0,-character->heading);
        Matrix_RotateZ(0,-*(float *)&character->field_0x90);
        Matrix_RotateX(0,0xc0490fd8);
        Matrix_TransformPoint(0,&local_294,&local_294);
        FUN_0002b160();
        fVar26 = (float10)maybe_Math_Atan2(local_294,local_28c);
        local_2b0 = (char *)(float)-fVar26;
        FUN_00030770(0);
        Matrix_LoadIdentity(0);
        Matrix_RotateY(0,-(float)local_2b0);
        Matrix_TransformPoint(0,&local_294,&local_294);
        FUN_0002b160();
        fVar26 = (float10)maybe_Math_Atan2(local_290,local_28c);
        fVar26 = -fVar26 * (float10)0.8;
        character->field_0x174 = 0;
      }
      else {
        iVar16 = iVar14;
        if (*(float *)&character->field_0x1b0 < 10.0 == (*(float *)&character->field_0x1b0 == 10.0))
        {
LAB_000d9b41:
          iVar14 = iVar16;
          if ((((char)character->field_0x175 < '\x01') ||
              (*(float *)&character->field_0x1b0 < 10.0 ==
               (*(float *)&character->field_0x1b0 == 10.0))) ||
             (pfVar22 = (float *)FUN_000ab7b0(&local_240,0x42b40000,&local_294,0x3e800000),
             pfVar22 == (float *)0x0)) goto LAB_000d9e22;
          local_294 = (byte *)(*pfVar22 - character->position[0]);
          local_290 = pfVar22[1] - (character->position[1] - 5.0);
          local_28c = (byte *)(pfVar22[2] - character->position[2]);
          FUN_00030770(0);
          Matrix_LoadIdentity(0);
          Matrix_RotateX(0,-*(float *)&character->field_0x88);
          Matrix_RotateY(0,-character->heading);
          Matrix_RotateZ(0,-*(float *)&character->field_0x90);
          Matrix_RotateX(0,0xc0490fd8);
          Matrix_TransformPoint(0,&local_294,&local_294);
          FUN_0002b160();
          fVar26 = (float10)maybe_Math_Atan2(local_294,local_28c);
          local_2b0 = (char *)(float)-fVar26;
          FUN_00030770(0);
          Matrix_LoadIdentity(0);
          Matrix_RotateY(0,-(float)local_2b0);
          Matrix_TransformPoint(0,&local_294,&local_294);
          FUN_0002b160();
          fVar26 = (float10)maybe_Math_Atan2(local_290,local_28c);
          fVar26 = -fVar26 * (float10)0.4;
          character->field_0x174 = 0;
        }
        else {
          uVar23 = maybe_g_level_id & 0x80000003;
          if ((int)uVar23 < 0) {
            uVar23 = (uVar23 - 1 | 0xfffffffc) + 1;
          }
          local_2a8 = (undefined1 *)0x42f00000;
          if (uVar23 != 3) {
            local_2a8 = (undefined1 *)0x42700000;
          }
          iVar15 = FUN_00039130(&local_240,local_2a8,&local_294,0x3e800000);
          if (iVar15 == 0) goto LAB_000d9b41;
          local_1ec = *(float *)(iVar15 + 0x14);
          local_294 = (byte *)(*(float *)((int)local_1ec + 0x20) - character->position[0]);
          local_290 = (*(float *)((int)local_1ec + 0x24) - 5.0) - (character->position[1] - 5.0);
          local_28c = (byte *)(*(float *)((int)local_1ec + 0x28) - character->position[2]);
          FUN_00030770(0);
          Matrix_LoadIdentity(0);
          Matrix_RotateX(0,-*(float *)&character->field_0x88);
          Matrix_RotateY(0,-character->heading);
          Matrix_RotateZ(0,-*(float *)&character->field_0x90);
          Matrix_RotateX(0,0xc0490fd8);
          Matrix_TransformPoint(0,&local_294,&local_294);
          FUN_0002b160();
          fVar26 = (float10)maybe_Math_Atan2(local_294,local_28c);
          local_2b0 = (char *)(float)-fVar26;
          FUN_00030770(0);
          Matrix_LoadIdentity(0);
          Matrix_RotateY(0,-(float)local_2b0);
          Matrix_TransformPoint(0,&local_294,&local_294);
          FUN_0002b160();
          fVar26 = (float10)maybe_Math_Atan2(local_290,local_28c);
          fVar26 = -fVar26 * (float10)0.4;
          character->field_0x174 = 0;
          character->field_0x21 = 1;
        }
LAB_000da09d:
        *(undefined4 *)&character->field_0x1b8 = 0;
      }
      if (*(int *)&character->field_0x170 != iVar14) {
        *(undefined4 *)&character->field_0x1b8 = 0;
      }
      if (1.0 <= *(float *)&character->field_0x1b4) {
        *(undefined4 *)&character->field_0x1b8 = 0;
      }
      *(int *)&character->field_0x170 = iVar14;
      if ((float10)-0.392699 <= fVar26) {
        if ((float10)0.392699 < fVar26) {
          fVar26 = (float10)0.392699;
        }
      }
      else {
        fVar26 = (float10)-0.392699;
      }
      character->aim_pitch =
           (float)((fVar26 - (float10)character->aim_pitch) * (float10)0.2 +
                  (float10)character->aim_pitch);
      character->aim_yaw = ((float)local_2b0 - character->aim_yaw) * 0.4 + character->aim_yaw;
      if (((iVar14 != 0) || (iVar15 != 0)) || (pfVar22 != (float *)0x0)) {
        cVar21 = character->field_0xa;
        if (((cVar21 != '\x03') && (cVar21 != '\x05')) &&
           ((cVar21 != '\x06' && (character->maybe_smoothed_speed < 0.4)))) {
          if (((0x13 < *(short *)&character->field_0x26) && (iVar15 != 0)) &&
             (*(int *)&character->field_0x2e0 != iVar15)) {
            FUN_000e6a60(0x209,0xffffffff,0x400,0);
            *(int *)&character->field_0x2e0 = iVar15;
          }
          character->field_0xa = 1;
        }
        goto LAB_000da20e;
      }
    }
    else {
      *(undefined4 *)&character->field_0x1b8 = 0;
      *(undefined4 *)&character->field_0x170 = 0;
      character->aim_pitch = -character->aim_pitch * 0.2 + character->aim_pitch;
      character->aim_yaw = -character->aim_yaw * 0.4 + character->aim_yaw;
    }
    cVar21 = character->field_0xa;
    if ((((cVar21 != '\x03') && (cVar21 != '\x04')) && (cVar21 != '\x05')) && (cVar21 != '\x06')) {
      character->field_0xa = 0;
    }
    *(undefined4 *)&character->field_0x2e0 = 0;
  }
LAB_000da20e:
  if (character->field_0x4 == '\x01') {
    local_250 = (byte *)0xc0000000;
    local_24c = &DAT_40800000;
    local_248 = (byte *)0x40200000;
    local_244 = 0;
    FUN_0002b2e0(local_264,&local_250);
    if (*(int *)&character->field_0x170 == 0) {
      FUN_000d3c20(character,&DAT_40800000);
      character->field_0xf = 4;
      character->field_0xe = 0x50;
    }
    else if (character->field_0x174 == '\0') {
      fVar26 = (float10)FUN_000c2e90(*(int *)&character->field_0x170);
      local_2ac = (byte *)(float)fVar26;
      local_264[2] = local_264[2] + (float)local_2ac;
      FUN_000d3c20(character,local_2ac);
      uVar10 = FUN_00126c6c();
      character->field_0xf = uVar10;
      iVar14 = *(int *)&character->field_0x170;
      fVar1 = *(float *)(iVar14 + 0xc) - *(float *)&character->field_0x150;
      fVar7 = *(float *)(iVar14 + 0x10) - *(float *)&character->field_0x154;
      fVar5 = *(float *)(iVar14 + 0x14) - *(float *)&character->field_0x158;
      fVar26 = (float10)FUN_0009f540(fVar1 * fVar1 + fVar7 * fVar7 + fVar5 * fVar5);
      if (fVar26 * (float10)0.5 <= (float10)20.0) {
        uVar10 = FUN_00126c6c();
        character->field_0xe = uVar10;
      }
      else {
        uVar10 = FUN_00126c6c();
        character->field_0xe = uVar10;
      }
    }
    FUN_00030770(0);
    Matrix_LoadIdentity(0);
    Matrix_Translate(0,character->position[0],character->position[1],character->position[2]);
    Matrix_RotateX(0,0x40490fd8);
    Matrix_RotateZ(0,*(undefined4 *)&character->field_0x90);
    Matrix_RotateY(0,character->heading);
    Matrix_RotateX(0,*(undefined4 *)&character->field_0x88);
    Matrix_RotateY(0,character->aim_yaw);
    Matrix_RotateX(0,character->aim_pitch);
    Matrix_TransformPoint(0,&local_250,&local_250);
    Matrix_TransformPoint(0,local_264,local_264);
    FUN_0002b160();
    if (10.0 < *(float *)&character->field_0x1b0) {
      FUN_000d3f00(character);
      iVar14 = *(int *)&character->field_0x170;
      if (iVar14 == 0) {
        *(undefined4 *)&character->field_0x1b8 = 0;
        character->field_0xa = 2;
        *(undefined4 *)&character->field_0x170 = 0;
      }
      else {
        cVar21 = character->field_0xa;
        *(float *)&character->field_0x1b8 = DAT_001db4a4 + *(float *)&character->field_0x1b8;
        if (((cVar21 != '\x03') && (cVar21 != '\x05')) && (cVar21 != '\x06')) {
          if (*(float *)(&DAT_00329770 + *(char *)(iVar14 + 2) * 0x50) < 10.0) {
            if ((*(char *)(iVar14 + 1) != '\x04') || (4 < *(short *)(iVar14 + 10)))
            goto LAB_000da47e;
            *(undefined4 *)&character->field_0x128 = 0;
            character->field_0xa = 6;
          }
          else if ((*(char *)(iVar14 + 1) == '\x04') && (*(short *)(iVar14 + 10) < 10)) {
            *(undefined4 *)&character->field_0x128 = 0;
            character->field_0xa = 5;
          }
          else {
LAB_000da47e:
            character->field_0xa = 2;
          }
        }
        if (character->field_0x174 == '\0') {
          iVar14 = *(int *)&character->field_0x170;
          bVar6 = false;
          local_254 = *(float *)(&DAT_00330624 + (char)character->field_0xb * 8) * 1.25;
          uVar23 = 0;
          if (*(char *)(iVar14 + 2) == '\"') {
            if (local_1f0 == 0) {
              if ((char)*(byte *)(iVar14 + 5) < '\0') {
LAB_000da4f9:
                bVar6 = true;
              }
            }
            else if ((*(byte *)(iVar14 + 5) & 0x40) != 0) goto LAB_000da4f9;
            uVar23 = 2;
LAB_000da503:
            if (bVar6) goto LAB_000da59d;
          }
          else if (*(char *)(iVar14 + 2) == 'L') {
            if (local_1f0 == 0) {
              if ((char)*(byte *)(iVar14 + 5) < '\0') {
                bVar6 = true;
                uVar23 = 1;
                goto LAB_000da503;
              }
            }
            else if ((*(byte *)(iVar14 + 5) & 0x40) != 0) {
              bVar6 = true;
            }
            uVar23 = 1;
            goto LAB_000da503;
          }
          FUN_000c5450(iVar14,local_264,character,local_254);
          if ((((DAT_00509728 == 5) || (DAT_00509728 == 7)) &&
              (FUN_000de490(0,0x60,0,1,*(undefined2 *)(iVar14 + 8)), uVar23 != 0)) && (uVar23 < 3))
          {
            cVar21 = *(char *)(iVar14 + 7);
            FUN_000de490(&DAT_00501e60 + cVar21 * 0x1b8,0x1b8,0,0,0xffffffff);
            if (uVar23 == 2) {
              FUN_000de490(*(undefined4 *)(&DAT_00506b10 + cVar21 * 4),0xa0,0,0,0xffffffff);
            }
          }
        }
      }
    }
LAB_000da59d:
    if (((*(float *)&character->field_0x1b4 == 0.0) || (10.0 <= *(float *)&character->field_0x1b4))
       || (character->field_0xa == '\x03')) {
      if ((0.0 < *(float *)&character->field_0x1b0) &&
         (fVar1 = *(float *)&character->field_0x1c0 + 0.05,
         *(float *)&character->field_0x1c0 = fVar1, 1.0 < fVar1)) {
        *(undefined4 *)&character->field_0x1c0 = 0x3f800000;
      }
    }
    else if ((character->field_0x175 != '\0') || (*(float *)&character->field_0x120 == 0.0)) {
      *(undefined4 *)&character->field_0x128 = 0;
      character->field_0xa = 3;
    }
  }
  puVar19 = &character->field_0x29e;
  iVar14 = 0xf;
  do {
    *puVar19 = puVar19[-0xe];
    *(undefined2 *)(puVar19 + 2) = *(undefined2 *)(puVar19 + -0xc);
    *(undefined2 *)(puVar19 + 4) = *(undefined2 *)(puVar19 + -10);
    *(undefined2 *)(puVar19 + 6) = *(undefined2 *)(puVar19 + -8);
    *(undefined2 *)(puVar19 + 8) = *(undefined2 *)(puVar19 + -6);
    *(undefined2 *)(puVar19 + 10) = *(undefined2 *)(puVar19 + -4);
    *(undefined2 *)(puVar19 + 0xc) = *(undefined2 *)(puVar19 + -2);
    puVar19 = puVar19 + -0xe;
    iVar14 = iVar14 + -1;
  } while (iVar14 != 0);
  if ((*(float *)&character->field_0x1c0 < 0.5) ||
     (((character->field_0xa != '\x02' &&
       ((character->field_0xa != '\x03' || (4.0 <= *(float *)&character->field_0x128)))) ||
      (character->field_0x2 == '\x19')))) {
    character->field_0x1cc = 0;
  }
  else {
    character->field_0x1cc = 1;
  }
  uVar13 = FUN_000e8be0(*(undefined4 *)&character->field_0x150,0x45000000);
  *(undefined2 *)&character->field_0x1ce = uVar13;
  uVar13 = FUN_000e8be0(*(undefined4 *)&character->field_0x154,0x45000000);
  *(undefined2 *)&character->field_0x1d0 = uVar13;
  uVar13 = FUN_000e8be0(*(undefined4 *)&character->field_0x158,0x45000000);
  *(undefined2 *)&character->field_0x1d2 = uVar13;
  uVar13 = FUN_000e8be0(character->shot_direction[0],0x45000000);
  *(undefined2 *)&character->field_0x1d4 = uVar13;
  uVar13 = FUN_000e8be0(character->shot_direction[1],0x45000000);
  *(undefined2 *)&character->field_0x1d6 = uVar13;
  uVar13 = FUN_000e8be0(character->shot_direction[2],0x45000000);
  psVar25 = (short *)&character->field_0x1dc;
  *(undefined2 *)&character->field_0x1d8 = uVar13;
  iVar14 = 3;
  psVar20 = psVar25;
  do {
    *psVar20 = *psVar20 + psVar20[3];
    psVar20[1] = psVar20[1] + psVar20[4];
    psVar20[2] = psVar20[2] + psVar20[5];
    psVar20[7] = psVar20[7] + psVar20[10];
    psVar20[8] = psVar20[8] + psVar20[0xb];
    psVar20[9] = psVar20[9] + psVar20[0xc];
    psVar20[0xe] = psVar20[0xe] + psVar20[0x11];
    psVar20[0xf] = psVar20[0xf] + psVar20[0x12];
    psVar20[0x10] = psVar20[0x10] + psVar20[0x13];
    psVar20[0x15] = psVar20[0x15] + psVar20[0x18];
    psVar20[0x16] = psVar20[0x16] + psVar20[0x19];
    psVar20[0x17] = psVar20[0x17] + psVar20[0x1a];
    psVar20[0x1c] = psVar20[0x1c] + psVar20[0x1f];
    psVar20[0x1d] = psVar20[0x1d] + psVar20[0x20];
    psVar20[0x1e] = psVar20[0x1e] + psVar20[0x21];
    psVar20 = psVar20 + 0x23;
    iVar14 = iVar14 + -1;
  } while (iVar14 != 0);
  iVar14 = 0xf;
  do {
    fVar26 = (float10)FUN_000e8c00(*psVar25 - psVar25[-7],0x45000000);
    local_2ac = (byte *)(float)fVar26;
    fVar26 = (float10)FUN_000e8c00(psVar25[1] - psVar25[-6],0x45000000);
    local_2a4 = (byte *)(float)fVar26;
    fVar26 = (float10)FUN_000e8c00(psVar25[2] - psVar25[-5],0x45000000);
    local_298 = (byte *)(float)fVar26;
    fVar26 = (float10)FUN_0009f540((float)((float10)(float)local_2ac * (float10)(float)local_2ac +
                                          (float10)(float)local_2a4 * (float10)(float)local_2a4 +
                                          fVar26 * (float10)(float)local_298));
    if ((float10)1.0 < fVar26) {
      local_284 = (byte *)(float)((float10)1.0 / fVar26);
      sVar11 = FUN_000e8be0((float)local_284 * (float)local_2ac,0x45000000);
      *psVar25 = sVar11 + psVar25[-7];
      sVar11 = FUN_000e8be0((float)local_284 * (float)local_2a4,0x45000000);
      psVar25[1] = sVar11 + psVar25[-6];
      sVar11 = FUN_000e8be0((float)local_284 * (float)local_298,0x45000000);
      psVar25[2] = sVar11 + psVar25[-5];
    }
    psVar25 = psVar25 + 7;
    iVar14 = iVar14 + -1;
  } while (iVar14 != 0);
  if (((*(float *)&character->field_0x1c0 < 0.5) ||
      (((cVar21 = character->field_0xa, cVar21 != '\x02' && (cVar21 != '\x05')) &&
       (cVar21 != '\x06')))) || (character->field_0x2 == '\x19')) {
    puVar19 = &character->field_0xc;
    *puVar19 = *puVar19 + -0x10;
    if ((char)*puVar19 < '\0') {
      character->field_0xc = 0;
    }
  }
  else {
    cVar21 = character->field_0xc + '\x10';
    character->field_0xc = cVar21;
    if ('d' < cVar21) {
      character->field_0xc = 100;
    }
  }
  if ((*(int *)&character->field_0x170 == 0) ||
     (((*(char *)(*(int *)&character->field_0x170 + 1) != '\x04' && (character->field_0xa != '\x05')
       ) && (character->field_0xa != '\x06')))) {
    if (((*(float *)&character->field_0x1c0 < 0.5) || (character->field_0xa != '\x02')) ||
       (character->field_0x2 == '\x19')) {
      cVar21 = character->field_0xd + -0xc;
      goto LAB_000da983;
    }
    cVar21 = character->field_0xd + '\x19';
    character->field_0xd = cVar21;
    if ('d' < cVar21) {
      character->field_0xd = 100;
    }
  }
  else {
    cVar21 = character->field_0xd + -6;
LAB_000da983:
    character->field_0xd = cVar21;
    if (cVar21 < '\0') {
      character->field_0xd = 0;
    }
  }
  cVar21 = FUN_00126c6c();
  character->field_0x10 = character->field_0x10 + cVar21;
  if (character->field_0x2 == '\x19') {
switchD_000daa0a_caseD_1:
    *(float *)&character->field_0x128 = *(float *)&character->field_0x128 + 1.0;
    *(short *)&character->field_0x26 = *(short *)&character->field_0x26 + 10;
    if (99 < *(short *)&character->field_0x26) {
      *(undefined2 *)&character->field_0x26 = 100;
    }
    goto switchD_000daa0a_default;
  }
  if ((char)character->field_0x2 < '\n') {
    local_254 = *(float *)&character->field_0x128;
    switch(character->field_0xa) {
    case 0:
      *(float *)&character->field_0x128 = *(float *)&character->field_0x128 + 1.0;
      *(short *)&character->field_0x26 = *(short *)&character->field_0x26 + -10;
      if (-1 < *(short *)&character->field_0x26) goto switchD_000daa0a_default;
      goto LAB_000dade5;
    case 1:
    case 2:
      goto switchD_000daa0a_caseD_1;
    case 3:
      fVar1 = *(float *)&character->field_0x128 + 1.0;
      *(float *)&character->field_0x128 = fVar1;
      if ((4.0 <= fVar1) && (local_254 < 4.0)) {
        cVar21 = character->field_0x175;
        if (cVar21 != 0) {
          character->field_0x175 = cVar21 + -1;
          fVar1 = character->shot_direction[cVar21 + 9];
          if (*(char *)((int)fVar1 + 1) == '\x06') {
            FUN_000c2cd0(&local_274,&character->field_0x150,0,fVar1);
            switch(*(undefined1 *)((int)fVar1 + 2)) {
            case 6:
              local_270 = (undefined1 *)((float)local_270 - 3.5);
              break;
            case 0x39:
            case 0x3a:
            case 0x3b:
LAB_000dabf1:
              local_270 = (undefined1 *)((float)local_270 - 3.0);
              break;
            case 0x4d:
            case 0x4e:
            case 0x57:
            case 0x58:
              local_270 = (undefined1 *)((float)local_270 - 0.5);
              break;
            case 0x4f:
              if (local_204 == 1) {
                local_270 = (undefined1 *)((float)local_270 - 4.5);
              }
              else {
                local_270 = (undefined1 *)((float)local_270 - 2.0);
              }
              break;
            case 0x54:
              if (local_204 != 1) goto LAB_000dabf1;
              local_270 = (undefined1 *)((float)local_270 - 5.5);
            }
            pfVar22 = (float *)((int)fVar1 + 0xc);
            FUN_0002b2e0(pfVar22,&local_274);
            *(float *)((int)fVar1 + 0x24) = character->shot_direction[0] * 4.0;
            *(float *)((int)fVar1 + 0x28) = character->shot_direction[1] * 4.0;
            fVar5 = character->shot_direction[2];
            *(undefined1 *)((int)fVar1 + 1) = 7;
            *(char *)((int)fVar1 + 4) = (char)local_1f0;
            *(undefined4 *)((int)fVar1 + 0x58) = 0;
            *(float *)((int)fVar1 + 0x2c) = fVar5 * 4.0;
            *pfVar22 = *pfVar22 - *(float *)((int)fVar1 + 0x24);
            *(float *)((int)fVar1 + 0x10) =
                 *(float *)((int)fVar1 + 0x10) - *(float *)((int)fVar1 + 0x28);
            *(float *)((int)fVar1 + 0x14) =
                 *(float *)((int)fVar1 + 0x14) - *(float *)((int)fVar1 + 0x2c);
            cVar21 = character->field_0xb;
            if (cVar21 == '\a') {
              bVar8 = *(byte *)((int)fVar1 + 5) | 0x30;
LAB_000dacc9:
              *(byte *)((int)fVar1 + 5) = bVar8;
            }
            else {
              if (cVar21 == '\b') {
                bVar8 = *(byte *)((int)fVar1 + 5) | 0x20;
                goto LAB_000dacc9;
              }
              if (cVar21 == '\t') {
                bVar8 = *(byte *)((int)fVar1 + 5) | 0x10;
                goto LAB_000dacc9;
              }
            }
            switch(*(undefined1 *)((int)fVar1 + 2)) {
            case 0x4d:
            case 0x4e:
            case 0x4f:
            case 0x57:
            case 0x58:
              *(undefined1 *)((int)fVar1 + 7) = 1;
            }
            FUN_000e6a60(0x211,0xffffffff,0x1000,0);
            if (((local_1ec != 0.0) && (*(short *)((int)local_1ec + 0x14) < 6)) &&
               (iVar14 = FUN_00126d5d(), iVar14 % 100 < 0x32)) {
              FUN_000e6a60(0x806,0xffffffff,0x1000,0);
            }
            if ((DAT_00509728 == 5) || (DAT_00509728 == 7)) {
              FUN_000de490(0,0x60,0,1,*(undefined2 *)((int)fVar1 + 8));
            }
          }
          FUN_000a0150(maybe_g_active_slot,&character->field_0x1,&DAT_003300fc,2,1);
        }
      }
      fVar1 = *(float *)&character->field_0x1c0 + 0.35;
      *(float *)&character->field_0x1c0 = fVar1;
      if (1.0 < fVar1) {
        *(undefined4 *)&character->field_0x1c0 = 0x3f800000;
      }
      *(short *)&character->field_0x26 = *(short *)&character->field_0x26 + 0x23;
      if (99 < *(short *)&character->field_0x26) {
        *(undefined2 *)&character->field_0x26 = 100;
      }
      if (10.0 <= *(float *)&character->field_0x128) {
        *(undefined4 *)&character->field_0x128 = 0x41200000;
        character->field_0xa = 4;
      }
      goto switchD_000daa0a_default;
    case 4:
      *(short *)&character->field_0x26 = *(short *)&character->field_0x26 + -10;
      if (-1 < *(short *)&character->field_0x26) goto switchD_000daa0a_default;
      goto LAB_000dade1;
    case 5:
      fVar1 = *(float *)&character->field_0x128 + 1.0;
      *(float *)&character->field_0x128 = fVar1;
      if ((fVar1 == 7.0) &&
         (iVar14 = FUN_000d0e00(*(undefined4 *)&character->field_0x2c0,3), iVar14 != 0)) {
        uVar27 = FUN_000d0e00(*(undefined4 *)&character->field_0x2c0,3,2);
        FUN_000d02d0(uVar27);
      }
      if (10.0 <= *(float *)&character->field_0x128) {
        *(undefined4 *)&character->field_0x128 = 0x41200000;
LAB_000dab17:
        character->field_0xa = 0;
        *(undefined4 *)&character->field_0x1b0 = 0xc0c00000;
        FUN_000e6590(2);
        FUN_000d3b70(character);
      }
      break;
    case 6:
      fVar1 = *(float *)&character->field_0x128 + 1.0;
      *(float *)&character->field_0x128 = fVar1;
      if ((fVar1 == 2.0) &&
         (iVar14 = FUN_000d0e00(*(undefined4 *)&character->field_0x2c0,3), iVar14 != 0)) {
        uVar27 = FUN_000d0e00(*(undefined4 *)&character->field_0x2c0,3,2);
        FUN_000d02d0(uVar27);
      }
      if (5.0 <= *(float *)&character->field_0x128) {
        *(undefined4 *)&character->field_0x128 = 0x40a00000;
        goto LAB_000dab17;
      }
      break;
    default:
      goto switchD_000daa0a_default;
    }
    *(short *)&character->field_0x26 = *(short *)&character->field_0x26 + 10;
    if (99 < *(short *)&character->field_0x26) {
      *(undefined2 *)&character->field_0x26 = 100;
    }
  }
  else {
LAB_000dade1:
    character->field_0xa = 0;
LAB_000dade5:
    *(undefined2 *)&character->field_0x26 = 0;
  }
switchD_000daa0a_default:
  *(float *)&character->field_0x1bc = *(float *)&character->field_0x1bc + 1.0;
  if ((((int)(maybe_g_level_id + ((int)maybe_g_level_id >> 0x1f & 3U)) >> 2 == 8) &&
      (maybe_g_level_id != 0x23)) && (character->field_0x14 == '\0')) {
    character->field_0x14 = 0xb;
    *(undefined2 *)&character->field_0x16 = 10;
  }
  *(short *)&character->field_0x58 = *(short *)&character->field_0x58 + -1;
  if (*(short *)&character->field_0x58 < -0x1d) {
    *(undefined2 *)&character->field_0x58 = 0x96;
    uVar23 = (int)(char)character->field_0x7 + 1U & 0x80000001;
    character->field_0x6 = character->field_0x7;
    if ((int)uVar23 < 0) {
      uVar23 = (uVar23 - 1 | 0xfffffffe) + 1;
    }
    character->field_0x7 = (char)uVar23;
  }
  if (local_1d8 != (char)character->field_0x2) {
    character->field_0x3 = (char)local_1d8;
  }
  FUN_000d4020(character);
  FUN_000ae5c0(character,&character->field_0x2c4);
  return;
}

