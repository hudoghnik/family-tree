"""Data structures produced by the GEDCOM loader (subset of the full graph model)."""

from __future__ import annotations

from dataclasses import dataclass, field
from enum import StrEnum


class ParentChildType(StrEnum):
    BIRTH = "birth"
    ADOPTED = "adopted"
    STEP = "step"
    FOSTER = "foster"
    UNKNOWN = "unknown"


@dataclass
class PersonName:
    given: str = ""
    surname: str = ""
    name_type: str | None = None  # e.g. "maiden"


@dataclass
class ParentChildLink:
    family_id: str
    link_type: ParentChildType = ParentChildType.UNKNOWN


@dataclass
class Person:
    id: str
    names: list[PersonName] = field(default_factory=list)
    sex: str | None = None
    parent_links: list[ParentChildLink] = field(default_factory=list)
    family_as_spouse: list[str] = field(default_factory=list)
    has_adoption_event: bool = False


@dataclass
class Family:
    id: str
    husband_id: str | None = None
    wife_id: str | None = None
    child_ids: list[str] = field(default_factory=list)


@dataclass
class GedcomDatabase:
    persons: dict[str, Person]
    families: dict[str, Family]

    @property
    def person_count(self) -> int:
        return len(self.persons)

    @property
    def family_count(self) -> int:
        return len(self.families)
