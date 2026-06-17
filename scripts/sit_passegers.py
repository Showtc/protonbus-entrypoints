import math

import bpy


def rename_sit_passengers():
    """
    Renomme les objets sélectionnés nommés "sit_passenger" (ou contenant ce nom)
    en "_sit_" avec un suffixe correspondant à leur rotation sur l'axe Z.
    """
    # Parcourir tous les objets sélectionnés
    for obj in bpy.context.selected_objects:
        # Vérifier si l'objet contient "sit_passenger" dans son nom
        if "sit_passenger" in obj.name:
            # Récupérer la rotation Z (qui est en radians) et la convertir en degrés
            rot_z_rad = obj.rotation_euler.z
            rot_z_deg = math.degrees(rot_z_rad)

            # Arrondir pour éviter les erreurs liées à la précision des flottants (ex: 89.9999°)
            rot_z_deg = round(rot_z_deg)

            # Normaliser la rotation pour l'avoir dans un intervalle [-180, 180]
            rot_z_deg = (rot_z_deg + 180) % 360 - 180

            # Appliquer le nouveau nom en fonction de la rotation
            if rot_z_deg == 0:
                obj.name = "_sit_"
            elif rot_z_deg == 90:
                obj.name = "_sit_rot90_"
            elif rot_z_deg == -90:
                obj.name = "_sit_rot-90_"
            elif abs(rot_z_deg) == 180:
                obj.name = "_sit_rot180_"
            else:
                # Si la rotation ne correspond pas exactement aux critères (ex: 45°),
                # on peut décider de l'ignorer ou de lui laisser la base "_sit_".
                print(
                    f"L'objet {obj.name} a une rotation Z de {rot_z_deg}° qui n'est pas prise en charge."
                )


if __name__ == "__main__":
    rename_sit_passengers()
