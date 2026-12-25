# Copyright 2025 MMD Tools authors
# This file is part of MMD Tools.

import bpy
from bpy_extras.anim_utils import (
    action_ensure_channelbag_for_slot,
    animdata_get_channelbag_for_assigned_slot,
)


FCurvesCollection = bpy.types.ActionChannelbagFCurves


def slot_for_datablock(action, datablock):
    """Reuse the assigned slot. A shared action can have several slots of the same ID type."""
    animation_data = datablock.animation_data
    if animation_data and animation_data.action == action and animation_data.action_slot:
        return animation_data.action_slot
    return action.slots.new(id_type=datablock.id_type, name=datablock.name)


def assigned_fcurves(animation_data):
    channelbag = animdata_get_channelbag_for_assigned_slot(animation_data)
    return channelbag.fcurves if channelbag else ()


def new_channelbag(action, datablock):
    return action_ensure_channelbag_for_slot(action, slot_for_datablock(action, datablock))


def assign_action_to_datablock(datablock, action, slot=None):
    animation_data = datablock.animation_data_create()
    if action and slot is None:
        slot = slot_for_datablock(action, datablock)
    animation_data.action = action
    if slot is not None:
        animation_data.action_slot = slot
