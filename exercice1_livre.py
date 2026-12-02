from dataclasses import dataclass, asdict, replace, field
import json


@dataclass(frozen=True, slots=True, order=True)
class Livre:
    sort_index: float = field(init=False, repr=False)
    titre: str
    auteur: str
    annee: int
    prix: float

    def __post_init__(self):
        # Nécessaire avec frozen=True pour initialiser le critère de tri (prix)
        object.__setattr__(self, "sort_index", self.prix)

    def to_json(self) -> str:
        donnees = asdict(self)
        donnees.pop("sort_index", None)
        return json.dumps(donnees, ensure_ascii=False)

    def promo(self, prix_reduit: float) -> "Livre":
        if prix_reduit < 0:
            raise ValueError("Le prix réduit ne peut pas être négatif.")
        return replace(self, prix=prix_reduit)

    @classmethod
    def from_json(cls, chaine_json: str) -> "Livre":
        data = json.loads(chaine_json)
        return cls(
            titre=data["titre"],
            auteur=data["auteur"],
            annee=int(data["annee"]),
            prix=float(data["prix"])
        )


if __name__ == "__main__":
    livre1 = Livre("1984", "George Orwell", 1949, 9.90)
    print("JSON original :", livre1.to_json())

    # Extension 1 : Promotion sans modifier l'original
    livre_promo = livre1.promo(6.50)
    print("Original intact :", livre1)
    print("Nouveau en promo :", livre_promo)

    # Extension 2 : Chargement depuis JSON
    json_str = '{"titre": "Dune", "auteur": "Frank Herbert", "annee": 1965, "prix": 14.5}'
    livre2 = Livre.from_json(json_str)
    print("Chargé depuis JSON :", livre2)

    # Extension 3 : Tri par prix croissant
    catalogue = [livre2, livre1, livre_promo]
    print("\nCatalogue trié par prix croissant :")
    for l in sorted(catalogue):
        print(f"  - {l.titre} : {l.prix:.2f} €")