import re

import bpy


class OBJECT_OT_increment_entry_number(bpy.types.Operator):
    """Increment/Decrement Entry Number"""

    bl_idname = "object.increment_entry_number"
    bl_label = "Increment/Decrement Entry Number"
    bl_options = {"REGISTER", "UNDO"}

    increment_value: bpy.props.IntProperty(
        name="Value (n)",
        description="Value to add/subtract",
        default=1,
    )

    def execute(self, context):
        pattern = re.compile(r"^(_r1[a-zA-Z])(\d+)(.*)$")
        count = 0

        for obj in context.selected_objects:
            match = pattern.match(obj.name)
            if match:
                prefix, number_str, suffix = match.groups()
                new_number = int(number_str) + self.increment_value

                if new_number >= 0:
                    new_number_str = str(new_number).zfill(len(number_str))
                else:
                    new_number_str = str(new_number)

                obj.name = f"{prefix}{new_number_str}{suffix}"
                count += 1

        self.report({"INFO"}, f"Updated {count} objects")
        return {"FINISHED"}

    def invoke(self, context, event):
        return context.window_manager.invoke_props_dialog(self)


def register():
    bpy.utils.register_class(OBJECT_OT_increment_entry_number)


def unregister():
    bpy.utils.unregister_class(OBJECT_OT_increment_entry_number)


if __name__ == "__main__":
    register()
    bpy.ops.object.increment_entry_number("INVOKE_DEFAULT")
