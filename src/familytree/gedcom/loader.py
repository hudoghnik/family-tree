"""Minimal GEDCOM 5.5.1 loader — enough to validate test fixtures and counts."""

from __future__ import annotations

from pathlib import Path

from familytree.gedcom.models import (
    Family,
    GedcomDatabase,
    ParentChildLink,
    ParentChildType,
    Person,
    PersonName,
)

_PEDI_MAP: dict[str, ParentChildType] = {
    "birth": ParentChildType.BIRTH,
    "adopted": ParentChildType.ADOPTED,
    "step": ParentChildType.STEP,
    "foster": ParentChildType.FOSTER,
}


def _parse_line(raw: str) -> tuple[int, str, str, str] | None:
    """Return (level, xref, tag, value) or None for empty lines."""
    line = raw.rstrip("\r\n")
    if not line.strip():
        return None
    parts = line.split(" ", 2)
    if len(parts) < 2:
        return None
    level = int(parts[0])
    if parts[1].startswith("@") and parts[1].endswith("@") and len(parts) >= 3:
        xref = parts[1]
        tag = parts[2].split(" ", 1)[0]
        rest = parts[2][len(tag) :].strip()
        return level, xref, tag, rest
    tag = parts[1]
    value = parts[2] if len(parts) > 2 else ""
    return level, "", tag, value


def _split_name_slash(value: str) -> tuple[str, str]:
    """GEDCOM NAME ... /Surname/ -> (given part, surname)."""
    if "/" not in value:
        return value.strip(), ""
    before, rest = value.split("/", 1)
    if "/" in rest:
        surname, _ = rest.split("/", 1)
    else:
        surname = rest
    return before.strip(), surname.strip()


def _xref(value: str) -> str:
    value = value.strip()
    if value.startswith("@") and value.endswith("@"):
        return value
    return f"@{value}@"


def load_gedcom(path: Path | str) -> GedcomDatabase:
    """Parse a GEDCOM file into persons and families (5.5.1 subset)."""
    file_path = Path(path)
    lines = file_path.read_text(encoding="utf-8").splitlines()

    persons: dict[str, Person] = {}
    families: dict[str, Family] = {}

    current_indi: str | None = None
    current_fam: str | None = None
    in_name_block = False
    current_name: PersonName | None = None
    last_famc_index: int | None = None

    for raw in lines:
        parsed = _parse_line(raw)
        if parsed is None:
            continue
        level, xref, tag, value = parsed

        if level == 0 and tag == "INDI" and xref:
            current_indi = xref
            current_fam = None
            in_name_block = False
            current_name = None
            last_famc_index = None
            persons.setdefault(current_indi, Person(id=current_indi))
            continue

        if level == 0 and tag == "FAM" and xref:
            current_fam = xref
            current_indi = None
            in_name_block = False
            families.setdefault(current_fam, Family(id=current_fam))
            continue

        if level == 0:
            current_indi = None
            current_fam = None
            in_name_block = False
            continue

        if current_indi and current_indi in persons:
            person = persons[current_indi]
            if level == 1 and tag == "NAME":
                given, surname = _split_name_slash(value)
                current_name = PersonName(given=given, surname=surname)
                person.names.append(current_name)
                in_name_block = True
            elif level == 1:
                in_name_block = False
                current_name = None
                if tag == "SEX":
                    person.sex = value.strip()
                elif tag == "FAMS" and value:
                    fam_id = _xref(value)
                    if fam_id not in person.family_as_spouse:
                        person.family_as_spouse.append(fam_id)
                elif tag == "FAMC" and value:
                    person.parent_links.append(
                        ParentChildLink(family_id=_xref(value), link_type=ParentChildType.UNKNOWN)
                    )
                    last_famc_index = len(person.parent_links) - 1
                elif tag == "ADOP":
                    person.has_adoption_event = True
            elif in_name_block and current_name is not None and level == 2:
                if tag == "TYPE":
                    current_name.name_type = value.strip().lower()
                elif tag == "GIVN":
                    current_name.given = value.strip()
                elif tag == "SURN":
                    current_name.surname = value.strip()
            elif level == 2 and tag == "PEDI" and last_famc_index is not None:
                link_type = _PEDI_MAP.get(value.strip().lower(), ParentChildType.UNKNOWN)
                person.parent_links[last_famc_index].link_type = link_type

        if current_fam and current_fam in families:
            fam = families[current_fam]
            if level == 1 and tag == "HUSB" and value:
                fam.husband_id = _xref(value)
            elif level == 1 and tag == "WIFE" and value:
                fam.wife_id = _xref(value)
            elif level == 1 and tag == "CHIL" and value:
                fam.child_ids.append(_xref(value))

    return GedcomDatabase(persons=persons, families=families)
