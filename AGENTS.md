# Entrypoints (entrypoints.py)

Sur blender j'ai des objets au nom :
- _r1a{NUMBER}_
- _r1b{NUMBER}_
- _r2z{NUMBER}_
- _r2y{NUMBER}_

Lorsqu'on copie colle ces objets, Blender ajoute un suffixe afin de distinguer les objets, dont le suffice a pour forme ".000", sachant que "000" est un nombre qui s'incrémente. De ce fait, il faut faire un script Python pour Blender (Version minimale 4.x+) afin de mettre le chiffre après le point dans "{NUMBER}" parmis la sélection active. Par ailleurs le premier objet n'a pas le suffixe ".000", de fait on commence à compter par 1.

Par exemple, j'ai ces objets : _r1a{NUMBER}_ puis _r1a{NUMBER}_.001 puis _r1a{NUMBER}_.002 , alors on aura _r1a1_ puis _r1a2_ _r1a3_
On peut remarquer comme dit précedemment que le premier objet n'ayant pas de suffixe, on commence à compter à partir de 1, tout en supprimant les 0 inutiles.

# Standing passengers (stand_passengers.py)

Fais un script Python pour Blender (Version minimale 4.x+), de copier l'objet 3D ayant pour nom "stand_passenger" plusieurs fois sur la surface d'un objet 3D ayant pour nom "passenger_floor_stand", en ayant un répartition aléatoire mais un espacement entre les objets d'un humain moyen dans un bus rempli. Il faut avoir une densité maximale de "stand_passenger" étant la position des humains, dans un bus. De plus, "passenger_floor_stand" est d'une forme quelconque, dont il faut faire attention aux bordures de cet objet, et "stand_passenger" n'a pas une taille correspondant à un humain.
Les objets 3D distribués sur cette surface auront un nom aléatoire parmi cette liste : _stand_, _stand_rot90_, _stand_rot-90_, _stand_rot180_

# Sit down passengers (sit_passegers.py)

Fais un script Python pour Blender (Version minimale 4.x+), qui permet de nommer parmis les objets sélectionnés ayant pour nom "sit_passenger" d'être remplacé par le nom "_sit_".
Par ailleurs, il faut ajouter le suffixe selon les critères suivant :
- Si sa rotation Z est de 0°, on ne rajoute pas de suffixe, d'où "_sit_"
- Si sa rotation Z est de 90°, on rajoute le suffixe "rot90_", d'où "_sit_rot90_"
- Si sa rotation Z est de -90°, on rajoute le suffixe "rot-90_", d'où "_sit_rot-90_"
- Si sa rotation Z est de 180°, on rajoute le suffixe "rot180_", d'où "_sit_rot180_"
