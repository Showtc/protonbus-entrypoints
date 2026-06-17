import bpy


def main():
    count = 0
    # Parcourt tous les objets du fichier Blender
    for obj in bpy.data.objects:
        if "r1a" in obj.name:
            old_name = obj.name
            # Remplace "r1a" par "r1b"
            obj.name = old_name.replace("r1a", "r1b")
            print(f"Renommé : '{old_name}' -> '{obj.name}'")
            count += 1

    print(f"Terminé. {count} objet(s) renommé(s).")


if __name__ == "__main__":
    main()
