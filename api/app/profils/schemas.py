from typing import Annotated, Any

from pydantic import BaseModel, ConfigDict, Field, field_validator


class ProfilEntree(BaseModel):
    model_config = ConfigDict(extra="forbid")

    metier_vise: str = Field(max_length=100)
    competences: list[Annotated[str, Field(max_length=50)]] = Field(max_length=20)

    @field_validator("metier_vise", mode="before")
    @classmethod
    def metier_vise_non_vide(cls, valeur: Any) -> Any:
        if isinstance(valeur, str):
            valeur = valeur.strip()
            if not valeur:
                raise ValueError("Le métier visé ne peut pas être vide.")
        return valeur

    @field_validator("competences", mode="before")
    @classmethod
    def nettoyer_competences(cls, valeur: Any) -> Any:
        if not isinstance(valeur, list):
            return valeur
        if len(valeur) > 20:
            raise ValueError("Un profil ne peut pas avoir plus de 20 compétences.")

        competences_nettoyees = []
        competences_vues = set()
        for competence in valeur:
            if not isinstance(competence, str):
                competences_nettoyees.append(competence)
                continue
            competence = competence.strip()
            cle = competence.casefold()
            if cle not in competences_vues:
                competences_vues.add(cle)
                competences_nettoyees.append(competence)
        return competences_nettoyees


class Profil(BaseModel):
    candidat_id: str
    metier_vise: str
    competences: list[str]
