from hopp.models import Hopp

# Exemple d'utilisation de la classe Hopp
hopp_instance = Hopp(
    question="Quel est votre langage de programmation préféré?",
    option_one="Python",
    option_two="JavaScript",
    option_three="Java"
)

# Si vous voulez sauvegarder cette instance dans la base de données Django
# Assurez-vous que votre projet Django est correctement configuré et que les migrations sont appliquées
# hopp_instance.save()
