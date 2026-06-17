"""
This script distributes 3D objects (representing standing passengers) on a specific floor mesh
in Blender. It uses raycasting to ensure passengers are tightly packed, avoid overlapping,
and do not step off the edges or into holes of irregularly shaped floor meshes.
"""

import math
import random

import bmesh
import bpy
from mathutils import Vector
from mathutils.bvhtree import BVHTree


def distribute_passengers():
    """
    Distributes passenger objects across a floor mesh.
    It uses a grid-based approach with random jittering and BVH raycasting
    to find valid spawn points. It checks for mesh borders, holes, and sudden
    slopes to ensure passengers are placed securely on the floor.
    """
    # Define target object names
    floor_name = "passenger_floor_stand"
    passenger_name = "stand_passenger"

    # Check if required objects exist in the scene
    if floor_name not in bpy.data.objects or passenger_name not in bpy.data.objects:
        return

    floor_obj = bpy.data.objects[floor_name]
    passenger_obj = bpy.data.objects[passenger_name]

    # List of random names to assign to the duplicated passenger objects
    names_list = ["_stand_", "_stand_rot90_", "_stand_rot-90_", "_stand_rot180_"]

    # Passenger dimensions and spacing parameters (in meters)
    human_radius = (
        0.15  # Radius of the space a human occupies (used for border detection)
    )
    min_distance = 0.25  # Minimum distance between the centers of two passengers

    # Evaluate the floor mesh with modifiers applied to get the actual geometry
    depsgraph = bpy.context.evaluated_depsgraph_get()
    floor_eval = floor_obj.evaluated_get(depsgraph)
    mesh = floor_eval.to_mesh()

    # Transform the mesh data to world coordinates for accurate raycasting
    mesh.transform(floor_obj.matrix_world)

    # Create a BVH tree from the mesh for fast raycast operations
    bm = bmesh.new()
    bm.from_mesh(mesh)
    bvh = BVHTree.FromBMesh(bm)

    # Calculate the world-space bounding box of the floor to define our search area
    bbox_corners = [
        floor_obj.matrix_world @ Vector(corner) for corner in floor_obj.bound_box
    ]
    min_x, max_x = min([v.x for v in bbox_corners]), max([v.x for v in bbox_corners])
    min_y, max_y = min([v.y for v in bbox_corners]), max([v.y for v in bbox_corners])
    max_z = (
        max([v.z for v in bbox_corners]) + 1.0
    )  # Start raycast 1 meter above the highest point

    # Generate a grid of test points with random jitter
    grid_size = min_distance * 0.6
    points_to_test = []

    x = min_x
    while x <= max_x:
        y = min_y
        while y <= max_y:
            # Add random offsets to avoid a perfect grid pattern (Poisson-disk like approximation)
            rand_x = x + random.uniform(-grid_size / 3, grid_size / 3)
            rand_y = y + random.uniform(-grid_size / 3, grid_size / 3)
            points_to_test.append(Vector((rand_x, rand_y, max_z)))
            y += grid_size
        x += grid_size

    # Shuffle points to make the placement sequence random and natural
    random.shuffle(points_to_test)
    placed_points = []

    collection = bpy.context.collection

    for ray_origin in points_to_test:
        # Cast a ray straight down along the Z axis
        ray_direction = Vector((0, 0, -1))
        location, _, _, _ = bvh.ray_cast(ray_origin, ray_direction)

        # If the ray hit the floor
        if location:
            is_valid_area = True

            # Verify 8 points in a circle around the hit location to check for borders or holes
            for a in [0, 45, 90, 135, 180, 225, 270, 315]:
                rad = math.radians(a)
                off = Vector(
                    (human_radius * math.cos(rad), human_radius * math.sin(rad), 0)
                )
                t_orig = ray_origin + off
                t_loc, _, _, _ = bvh.ray_cast(t_orig, ray_direction)

                # Invalidate if the test ray doesn't hit anything (hole/edge)
                # or hits a surface with a significant height difference (steps/curbs)
                if not t_loc or abs(t_loc.z - location.z) > 0.05:
                    is_valid_area = False
                    break

            if not is_valid_area:
                continue

            # Check the distance against all previously placed passengers to prevent overlap
            too_close = False
            for p in placed_points:
                if (
                    Vector((location.x, location.y, 0)) - Vector((p.x, p.y, 0))
                ).length < min_distance:
                    too_close = True
                    break

            # If the point is valid and not too close to others, spawn a passenger
            if not too_close:
                placed_points.append(location)

                # Duplicate the passenger object and its mesh data
                new_passenger = passenger_obj.copy()
                if passenger_obj.data:
                    new_passenger.data = passenger_obj.data.copy()

                new_passenger.location = location
                new_passenger.name = random.choice(names_list)
                collection.objects.link(new_passenger)

    # Free memory by clearing temporary BMesh and evaluated mesh data
    floor_eval.to_mesh_clear()
    bm.free()


if __name__ == "__main__":
    distribute_passengers()
