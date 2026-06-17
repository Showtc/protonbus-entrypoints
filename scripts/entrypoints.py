import math

import bpy

# Sort selected objects by name to ensure .009 is processed before .010
selected_ordered = sorted(bpy.context.selected_objects, key=lambda o: o.name)

# Keep track of X,Y positions that have already received a "teleport_" suffix
processed_stacks = []

for obj in selected_ordered:
    name = obj.name
    # Use world position to handle parented objects or groups correctly
    world_pos = obj.matrix_world.to_translation()

    # Create a unique key for the X,Y position (rounded to 1cm tolerance)
    stack_key = (round(world_pos.x, 2), round(world_pos.y, 2))

    # Check if there is another object at the same X,Y but different Z in the scene
    has_vertical_partner = False
    for other in bpy.context.scene.objects:
        if obj == other:
            continue

        other_pos = other.matrix_world.to_translation()

        # Compare X and Y with tolerance, and check if Z is different
        if (
            math.isclose(world_pos.x, other_pos.x, abs_tol=0.01)
            and math.isclose(world_pos.y, other_pos.y, abs_tol=0.01)
            and not math.isclose(world_pos.z, other_pos.z, abs_tol=0.01)
        ):
            has_vertical_partner = True
            break

    # Handle sequence numbering (Blender's .001, .002 suffixes)
    if "." in name:
        base, suffix = name.rsplit(".", 1)
        seq_num = int(suffix) + 1
    else:
        base = name
        seq_num = 1

    # Remove existing "teleport_" to prevent duplicates if script is re-run
    base = base.replace("teleport_", "")
    new_name = base.replace("{NUMBER}", str(seq_num))

    # Apply suffix to the FIRST object encountered in a vertical stack
    if has_vertical_partner and stack_key not in processed_stacks:
        new_name += "teleport_"
        # Mark this stack as processed so subsequent objects in it don't get the suffix
        processed_stacks.append(stack_key)

    obj.name = new_name
