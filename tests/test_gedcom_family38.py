"""Tests against the fictional family38 GEDCOM fixture."""

from pathlib import Path

import pytest

from familytree.gedcom import load_gedcom
from familytree.gedcom.models import ParentChildType

FIXTURE = Path(__file__).resolve().parent / "data" / "family38" / "family.ged"


@pytest.fixture(scope="module")
def db():
    return load_gedcom(FIXTURE)


def test_person_and_family_counts(db) -> None:
    assert db.person_count == 38
    assert db.family_count == 14


def test_all_person_ids_present(db) -> None:
    expected = {f"@I{i}@" for i in range(1, 39)}
    assert set(db.persons.keys()) == expected


def test_adopted_child_timofey(db) -> None:
    person = db.persons["@I30@"]
    assert person.has_adoption_event
    adopted_links = [ln for ln in person.parent_links if ln.link_type == ParentChildType.ADOPTED]
    assert len(adopted_links) >= 1
    assert adopted_links[0].family_id == "@F8@"
    fam = db.families["@F8@"]
    assert "@I30@" in fam.child_ids


def test_remarriage_mstislav_two_unions(db) -> None:
    person = db.persons["@I7@"]
    assert person.family_as_spouse == ["@F5@", "@F6@"]
    assert db.families["@F5@"].wife_id == "@I11@"
    assert db.families["@F6@"].wife_id == "@I12@"
    assert db.families["@F5@"].husband_id == "@I7@"
    assert db.families["@F6@"].husband_id == "@I7@"


def test_maiden_name_parsed(db) -> None:
    person = db.persons["@I8@"]
    maiden = [n for n in person.names if n.name_type == "maiden"]
    assert len(maiden) == 1
    assert "Вознесенская" in maiden[0].surname
