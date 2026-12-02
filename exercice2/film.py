from dataclasses import dataclass, asdict, field
import json


@dataclass(frozen=True, slots=True, order=True)
class Film:
    sort_index: float = field(init=False, repr=False)
    titre: str
    realisateur: str
    annee: int
    note: float

    def __post_init__(self):
        if not isinstance(self.titre, str) or not self.titre.strip():
            raise ValueError("Le titre du film ne peut pas être vide.")
        if not isinstance(self.realisateur, str) or not self.realisateur.strip():
            raise ValueError("Le réalisateur ne peut pas être vide.")
        if isinstance(self.annee, bool) or not isinstance(self.annee, int) or self.annee < 1888:
            raise ValueError("L'année doit être un entier valide (>= 1888).")
        if isinstance(self.note, bool) or not isinstance(self.note, (int, float)) or not (0 <= self.note <= 10):
            raise ValueError("La note doit être un nombre compris entre 0 et 10.")

        object.__setattr__(self, "note", float(self.note))
        object.__setattr__(self, "sort_index", float(self.note))

    def est_classique(self) -> bool:
        return self.annee < 2000

    def to_json(self) -> str:
        donnees = asdict(self)
        donnees.pop("sort_index", None)
        return json.dumps(donnees, ensure_ascii=False)

    @classmethod
    def from_json(cls, chaine_json: str) -> "Film":
        if not chaine_json or not isinstance(chaine_json, str):
            raise ValueError("La chaîne JSON fournie est invalide.")
        data = json.loads(chaine_json)
        return cls(
            titre=data["titre"],
            realisateur=data["realisateur"],
            annee=data["annee"],
            note=data["note"]
        )


def exporter_favoris_json(films: list[Film]) -> str:
    """Sérialise une liste de films favoris en une chaîne JSON."""
    liste_dicts = []
    for film in films:
        d = asdict(film)
        d.pop("sort_index", None)
        liste_dicts.append(d)
    return json.dumps(liste_dicts, ensure_ascii=False, indent=2)


def importer_favoris_json(chaine_json: str) -> list[Film]:
    """Reconstitue une liste de films favoris depuis une chaîne JSON."""
    donnees = json.loads(chaine_json)
    return [
        Film(
            titre=item["titre"],
            realisateur=item["realisateur"],
            annee=item["annee"],
            note=item["note"]
        )
        for item in donnees
    ]


if __name__ == "__main__":
    f1 = Film("Inception", "Christopher Nolan", 2010, 8.8)
    f2 = Film("Pulp Fiction", "Quentin Tarantino", 1994, 8.9)
    f3 = Film("Le Parrain", "Francis Ford Coppola", 1972, 9.2)

    print("JSON f1 :", f1.to_json())
    print("Pulp Fiction est classique ?", f2.est_classique())

    favoris = sorted([f3, f1, f2])
    print("\nFavoris triés par note croissante :")
    for f in favoris:
        print(f"  - {f.titre} ({f.annee}) : {f.note}/10")