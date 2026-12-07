"""Generates the tables of the annex on the TVD interface:

- docs/<lang>/animaltracing-attributes.md: the field of the AnimalTracing
  openAPI that each class and attribute of the data model corresponds to (from
  the :animalTracingTerm of the node and property shapes);
- docs/<lang>/animaltracing.md: which enum each code list derives from, and,
  for the lists taken from the Hilfsmittel, the counterparts of their values in
  the interface (from src/rdf/mappings/animaltracing.ttl).

The helpers come from generate_shacl_docs.py, so the tables look and link like
those of the chapter on code lists.
"""

import argparse
from pathlib import Path

from rdflib import Graph, Namespace, URIRef
from rdflib.namespace import SH

from rdflib.namespace import RDFS

from generate_shacl_docs import (build_grid_table, code, code_list_label, code_list_slug,
                                 get_localized_value, natural_key, qname_link, sanitize_cell,
                                 slugify)

SCHEMA = Namespace("http://schema.org/")
ANIMAL_TRACING_TERM = URIRef("https://agriculture.ld.admin.ch/eCH-0309/1/animalTracingTerm")

TRANSLATIONS = {
    "en": {
        "class": "Class", "attribute": "Attribute", "field": "Field of the TVD interface",
        "whole_class": "(class)", "none": "–",
        "attributes_caption": "Fields of the TVD interface that the classes and attributes of the data model correspond to.",
        "code_list": "Code list", "enum": "Enum of the interface",
        "enums_caption": "Enums of the TVD interface from which the code lists take their codes.",
        "code": "Code", "name": "Name", "counterparts": "TVD interface",
        "caption": "Corresponding values of the code list {name} in the TVD interface.",
    },
    "de": {
        "class": "Klasse", "attribute": "Attribut", "field": "Feld der TVD-Schnittstelle",
        "whole_class": "(Klasse)", "none": "–",
        "attributes_caption": "Felder der TVD-Schnittstelle, denen die Klassen und Attribute des Datenmodells entsprechen.",
        "code_list": "Wertebereich", "enum": "Enumeration der Schnittstelle",
        "enums_caption": "Enumerationen der TVD-Schnittstelle, aus denen die Wertebereiche ihre Codes beziehen.",
        "code": "Code", "name": "Name", "counterparts": "TVD-Schnittstelle",
        "caption": "Entsprechungen der Werte des Wertebereichs {name} in der TVD-Schnittstelle.",
    },
    "fr": {
        "class": "Classe", "attribute": "Attribut", "field": "Champ de l'interface de la BDTA",
        "whole_class": "(classe)", "none": "–",
        "attributes_caption": "Champs de l'interface de la BDTA auxquels correspondent les classes et les attributs du modèle de données.",
        "code_list": "Domaine de valeurs", "enum": "Énumération de l'interface",
        "enums_caption": "Énumérations de l'interface de la BDTA dont les domaines de valeurs tirent leurs codes.",
        "code": "Code", "name": "Nom", "counterparts": "Interface de la BDTA",
        "caption": "Équivalents des valeurs du domaine de valeurs {name} dans l'interface de la BDTA.",
    },
    "it": {
        "class": "Classe", "attribute": "Attributo", "field": "Campo dell'interfaccia della BDTA",
        "whole_class": "(classe)", "none": "–",
        "attributes_caption": "Campi dell'interfaccia della BDTA a cui corrispondono le classi e gli attributi del modello di dati.",
        "code_list": "Elenco di codici", "enum": "Enumerazione dell'interfaccia",
        "enums_caption": "Enumerazioni dell'interfaccia della BDTA da cui gli elenchi di codici traggono i loro codici.",
        "code": "Codice", "name": "Nome", "counterparts": "Interfaccia della BDTA",
        "caption": "Equivalenti dei valori dell'elenco di codici {name} nell'interfaccia della BDTA.",
    },
}


def derived_enums(shapes):
    """(code list, enum) for every property shape that restricts its values to a
    code list and names the enum of the interface the list derives from. A term
    with a dot is a field (Schema.field), not an enum."""
    pairs = set()
    for prop, enum in shapes.subject_objects(ANIMAL_TRACING_TERM):
        if "." in str(enum):
            continue
        for node in shapes.objects(prop, SH.node):
            for nested in shapes.objects(node, SH.property):
                if shapes.value(nested, SH.path) == SCHEMA.inCodeSet:
                    pairs.add((shapes.value(nested, SH.hasValue), str(enum)))
    return pairs


def by_order(g, nodes, label):
    """Nodes by their sh:order, then by label."""
    def key(node):
        order = g.value(node, SH.order)
        return (order.toPython() if order is not None else 9999, (label(node) or "").lower())
    return sorted(nodes, key=key)


def attribute_annex(shapes, lang, trans):
    """One row per class of the data model, followed by one row per attribute,
    with the fields of the interface; a class or attribute without a
    counterpart shows a dash. The attributes of a class without a counterpart,
    such as the group notifications, are left out: they would all be dashes."""
    terms = lambda node: "\\\n".join(code(t) for t in sorted(str(t) for t in shapes.objects(node, ANIMAL_TRACING_TERM))) or trans["none"]
    shape_label = lambda shape: get_localized_value(shapes, shape, [RDFS.label, SH.name], lang)
    prop_label = lambda prop: get_localized_value(shapes, prop, [SH.name, RDFS.label], lang)
    rows = []
    for shape in by_order(shapes, set(shapes.subjects(SH.targetClass, None)), shape_label):
        slug = "nodeshape-" + slugify(str(shape).split("/")[-1])
        rows.append([f"[{sanitize_cell(shape_label(shape))}](#sec-{slug})", trans["whole_class"], terms(shape)])
        if (shape, ANIMAL_TRACING_TERM, None) not in shapes:
            continue
        for prop in by_order(shapes, list(shapes.objects(shape, SH.property)), prop_label):
            path = shapes.value(prop, SH.path)
            rows.append(["", f"{sanitize_cell(prop_label(prop))} ({qname_link(shapes, path)})", terms(prop)])
    lines = build_grid_table([trans["class"], trans["attribute"], trans["field"]], rows, [20, 30, 45])
    lines.append("")
    lines.append(f": {trans['attributes_caption']} {{#tbl-animaltracing-attributes tbl-colwidths=\"[20,30,50]\"}}")
    lines.append("")
    return lines


def annex(data, shapes, mappings, lang, trans):
    lines = []
    list_link = lambda cl: f"[{sanitize_cell(code_list_label(data, data, cl, lang))}](#sec-{code_list_slug(cl)})"

    rows = [[list_link(cl), code(enum)]
            for cl, enum in sorted(derived_enums(shapes),
                                   key=lambda p: code_list_label(data, data, p[0], lang).lower())]
    lines.extend(build_grid_table([trans["code_list"], trans["enum"]], rows, [40, 40]))
    lines.append("")
    lines.append(f": {trans['enums_caption']} {{#tbl-animaltracing-enums tbl-colwidths=\"[45,55]\"}}")
    lines.append("")

    by_list = {}
    for value in set(mappings.subjects(ANIMAL_TRACING_TERM, None)):
        for code_list in data.objects(value, SCHEMA.inCodeSet):
            by_list.setdefault(code_list, []).append(value)

    for code_list in sorted(by_list, key=lambda cl: code_list_label(data, data, cl, lang).lower()):
        rows = []
        longest = 0
        for value in sorted(by_list[code_list], key=lambda v: natural_key(data.value(v, SCHEMA.codeValue) or "")):
            code_value = str(data.value(value, SCHEMA.codeValue))
            longest = max(longest, len(code_value))
            terms = sorted(str(t) for t in mappings.objects(value, ANIMAL_TRACING_TERM))
            rows.append([f"[{code(code_value)}]({value})",
                         sanitize_cell(get_localized_value(data, value, [SCHEMA.name], lang) or ""),
                         # one counterpart per line: a Markdown hard line break
                         "\\\n".join(code(t) for t in terms)])
        lines.extend(build_grid_table([trans["code"], trans["name"], trans["counterparts"]], rows, [20, 30, 45]))
        lines.append("")
        # A code cannot wrap, so the code column is as wide as the longest code;
        # the interface column holds names like EnumCattleNotificationType.Slaughtering.
        code_width = min(30, max(14, round(longest * 1.15) + 2))
        widths = f"[{code_width},{55 - code_width},45]"
        label = sanitize_cell(code_list_label(data, data, code_list, lang))
        lines.append(f": {trans['caption'].format(name=label)} "
                     f"{{#tbl-animaltracing-{code_list_slug(code_list)} tbl-colwidths=\"{widths}\"}}")
        lines.append("")
    return lines


def main():
    parser = argparse.ArgumentParser(description="Generate the annex on the TVD interface.")
    parser.add_argument("-c", "--codelists", required=True, help="Code lists (.ttl)")
    parser.add_argument("-s", "--shapes", required=True, help="SHACL shapes of the data model (.ttl)")
    parser.add_argument("-m", "--mappings", required=True, help="Counterparts in the interface (.ttl)")
    parser.add_argument("-d", "--docs_dir", required=True, help="Docs directory containing language subdirectories")
    args = parser.parse_args()

    data = Graph().parse(args.codelists, format="turtle")
    shapes = Graph().parse(args.shapes, format="turtle")
    mappings = Graph().parse(args.mappings, format="turtle")

    docs_dir = Path(args.docs_dir)
    for lang, trans in TRANSLATIONS.items():
        if not (docs_dir / lang).is_dir():
            continue
        with open(docs_dir / lang / "animaltracing-attributes.md", "w", encoding="utf-8") as f:
            f.write("\n".join(attribute_annex(shapes, lang, trans)))
        with open(docs_dir / lang / "animaltracing.md", "w", encoding="utf-8") as f:
            f.write("\n".join(annex(data, shapes, mappings, lang, trans)))


if __name__ == "__main__":
    main()
