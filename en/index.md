# Animal movement data

December 7, 2026

- [Note](#sec-note)
- [<span class="toc-section-number">1</span>
  Introduction](#sec-introduction)
  - [<span class="toc-section-number">1.1</span> Status](#sec-status)
  - [<span class="toc-section-number">1.2</span> Field of
    application](#sec-scope-of-application)
  - [<span class="toc-section-number">1.3</span> Animal movement
    reporting in Switzerland](#sec-animal-movement-reporting)
  - [<span class="toc-section-number">1.4</span>
    References](#sec-references)
- [<span class="toc-section-number">2</span> Short names and
  namespaces](#sec-namespaces)
- [<span class="toc-section-number">3</span> Data
  Model](#sec-data-model)
  - [<span class="toc-section-number">3.1</span> Legal
    unit](#sec-nodeshape-legalunit)
  - [<span class="toc-section-number">3.2</span> Animal
    keeper](#sec-nodeshape-animalkeeper)
  - [<span class="toc-section-number">3.3</span> Local
    unit](#sec-nodeshape-localunit)
  - [<span class="toc-section-number">3.4</span> Individual
    animal](#sec-nodeshape-animal)
  - [<span class="toc-section-number">3.5</span>
    Ruminant](#sec-nodeshape-ruminant)
  - [<span class="toc-section-number">3.6</span>
    Equid](#sec-nodeshape-equid)
  - [<span class="toc-section-number">3.7</span> Individual animal
    notification](#sec-nodeshape-animalnotification)
  - [<span class="toc-section-number">3.8</span> Group
    notification](#sec-nodeshape-groupnotification)
  - [<span class="toc-section-number">3.9</span>
    Stay](#sec-nodeshape-stay)
- [<span class="toc-section-number">4</span> Code
  lists](#sec-code-lists)
  - [<span class="toc-section-number">4.1</span> Animal history
    state](#sec-codelist-animalhistorystate)
  - [<span class="toc-section-number">4.2</span> Equid notification
    state](#sec-codelist-equidnotificationstate)
  - [<span class="toc-section-number">4.3</span> Equid
    species](#sec-codelist-equidspecies)
  - [<span class="toc-section-number">4.4</span> Farm
    type](#sec-codelist-farmtype)
  - [<span class="toc-section-number">4.5</span>
    Gender](#sec-codelist-gender)
  - [<span class="toc-section-number">4.6</span>
    Genus](#sec-codelist-genus)
  - [<span class="toc-section-number">4.7</span> Notification
    type](#sec-codelist-notificationtype)
  - [<span class="toc-section-number">4.8</span> Type of use (cattle,
    sheep, goats)](#sec-codelist-animaltypeofuse)
  - [<span class="toc-section-number">4.9</span> Type of use
    (equids)](#sec-codelist-equidtypeofusage)
  - [<span class="toc-section-number">4.10</span> Withers
    class](#sec-codelist-equidwithersclass)
- [<span class="toc-section-number">5</span> Safety
  considerations](#sec-safety-consideration)
- [<span class="toc-section-number">6</span>
  Disclaimer](#sec-disclaimer)
- [<span class="toc-section-number">7</span>
  Copyrights](#sec-copyrights)
- [<span class="toc-section-number">8</span> Annex A -
  References](#sec-appendix-a)
- [<span class="toc-section-number">9</span> Annex B - Cooperation and
  Verification](#sec-appendix-b)
- [<span class="toc-section-number">10</span> Annex C - Abbreviations
  and Glossary](#sec-appendix-c)
- [<span class="toc-section-number">11</span> Annex D - Mapping to the
  TVD interface](#sec-appendix-d)
- [<span class="toc-section-number">12</span> Annex E - Changes in
  comparison to previous version](#sec-appendix-e)
- [<span class="toc-section-number">13</span> Annex F - Table of
  figures](#sec-appendix-f)
- [<span class="toc-section-number">14</span> Annex G - Table of
  tables](#sec-appendix-g)

# Note

This document uses a gender-neutral formulation when referring to
persons. This is based on the guidelines (German) of the Federal
Chancellery. Depending on the situation, paired forms (citizens),
gender-abstract forms (insured person), gender-neutral forms (insured
person) or paraphrases with-out personal reference are used. The generic
masculine (citizen) is not permitted. Full forms are used in continuous
texts, i.e. in texts consisting of formulated sentences. Short forms can
be used in ab-breviated text passages, namely in tables. The short form
is used with a slash but without an ellipsis (referent). Gender
asterisks and similar spellings are not used.

# Introduction

## Status

In progress: Use is permitted only within the technical group and the
Experts’ Committee.

## Field of application

This document describes the data of the animal movement database (TVD)
semantically, so that specialists without in-depth IT knowledge can also
gain a better understanding of the data.

## Animal movement reporting in Switzerland

In the 1990s, Swiss agriculture and the food industry were severely
challenged by the animal disease BSE. When the realisation that the
disease could be transmitted from animals to humans was confirmed in
1996, this caused great uncertainty. Expectations regarding the safety
of food of animal origin rose as a result, as did awareness of the
importance of food control. The approach «from stable to table» became
established. Risk-based surveillance, seamless traceability of farm
animals, control of animal movements, the obligation to declare origin
and quality controls throughout the production and processing chain have
formed the basis for a high standard of food safety ever since
\[Bundesrat 2015\].

The BSE experience led to the establishment of a national animal
movement database (TVD) in 1999. Article 7a and Articles 13–15 of the
Animal Diseases Act \[TSG\] and Title 2, Sections 1, 1a and 2a of the
Animal Diseases Ordinance \[TSV\] set out the basic legal provisions on
the identification/marking and the registration of farm animals as well
as the associated reporting obligations. They follow European
legislation on the same subject \[EUR-Lex\] (Regulation (EU) 2016/429 on
transmissible animal diseases; Delegated Regulation (EU) 2019/2035 on
establishments keeping terrestrial animals and hatcheries, and on
traceability).

While only cattle were subject to reporting from 1999, pigs and equids
followed from 2011, although pigs are to this day not reported as
individual animals. From 2014 and 2020 respectively, the obligation to
report to the TVD also applied to small ruminants (sheep and goats). At
the beginning, in 2014, this concerned only the slaughterhouses. Since
2014 there has also been an obligation to report poultry
\[TVD-Verordnung, version of 1 January 2014, p. 20\]. Since January
2020, keepers of small ruminants have been included in individual animal
reporting as well \[IdTVD-V, Annex 1\]. The identification and marking
of cloven-hoofed animals with ear tags, the individual registration of
cattle, sheep and goats in the TVD, and the reporting of animal
arrivals, animal departures (an animal leaves a holding alive), births,
imports, exports, slaughter, on-farm slaughter and death (an animal is
deregistered as no longer living) are mandatory for all animal keepers
in Switzerland \[TSG, Art. 14 and 15a\]. Reports are also subject to
statutory reporting deadlines \[TSV, Art. 14\].

The TVD is part of a system landscape spanning agriculture, veterinary
affairs and food safety. The central entry point is the Agate portal
\[Agate\]. <a href="#fig-system-map" class="quarto-xref">Figure 1</a>
shows the IT systems and organisations around the TVD and the data that
flows between them.

<div id="fig-system-map">

<img src="../assets/img/tvd_system_map_de.svg" class="lightbox"
style="width:100.0%" data-fig-align="center" />

Figure 1: System landscape of the TVD. IT systems and organisations
around the animal tracing database and the data flows between them,
grouped by the domains agriculture, veterinary services and food safety.
The figure is available in German only.

</div>

The Ordinance on Identitas AG and the animal movement database
\[IdTVD-V\] further sets out the content relating to animal movements,
the tasks of Identitas AG and the rights of access to the data. The
importance of identifying/marking farm animals goes far beyond the
subject of animal disease and therefore also found its way into
agricultural legislation \[LwG\] (Agriculture Act LwG, Articles 165g,
177 and 185) and various associated ordinances. The animal movement data
have become an indispensable component in implementing agricultural
policy measures, for example animal-related direct payments \[DZV, Title
2, Chapter 5, Sections 7–9\], the determination of nutrient flows or
agri-environmental monitoring \[Agrarumweltmonitoring\]. The data also
serve as a basis for the structural survey of Swiss agriculture \[STRU\]
and for agricultural statistics in general \[Agristat\].
<a href="#fig-system-map" class="quarto-xref">Figure 1</a> shows some of
these data flows.

Animal movement reporting quickly became established along the entire
food value chain as well. Programmes with animal welfare, traceability
and origin commitments rely on it \[Labelbase; Proviande\]. The variety
of animal information from animal movement reporting is also reflected
in the publicly available datasets of the Tierstatistik open data
platform \[Tierstatistik\].

The technical interface description in this document is based on the
technical service description AnimalTracing v1.32.1 and on the openAPI
specification v1.0 \[AnimalTracing openAPI\].

## References

Interfaces: AnimalTracing API, technical service description
AnimalTracing

# Short names and namespaces

In the diagram and the tables, classes, attributes and values are
referred to by short names, e.g. `:animal` or `eCH-0261:LocalUnit`. The
part before the colon is a prefix. It stands for the beginning of a
globally unique name, a so-called IRI, which is structured like a web
address. <a href="#tbl-namespaces" class="quarto-xref">Table 1</a> shows
all prefixes used in this document. The full IRI of `genus:Cattle` is
<https://agriculture.ld.admin.ch/eCH-0309/1/genus/Cattle>. An IRI is
first and foremost a name. Whether it can also be opened depends on
whether its publisher provides information at that address. The IRIs of
this document (with the namespace
`https://agriculture.ld.admin.ch/eCH-0309/1/`) are provided by the FOAG
on LINDAS, the federal Linked Data Service. They can therefore be
opened. Prefixes such as `eCH-0261:` show that a term is taken from
another standard, in this case eCH-0261 \[eCH-0261 1.1.0\]. The
namespace is defined by eCH-0261 itself, but nothing can be retrieved at
these IRIs. The Turtle specification describes how such [*prefixed
names*](https://www.w3.org/TR/turtle/#prefixed-name) are resolved
\[Turtle\].

<div id="tbl-namespaces">

Table 1: Namespaces used in eCH-0309 – Animal movement data.

| Prefix    | Namespace                                            |
|:----------|:-----------------------------------------------------|
| :         | https://agriculture.ld.admin.ch/eCH-0309/1/          |
| codelist: | https://agriculture.ld.admin.ch/eCH-0309/1/codelist/ |
| eCH-0261: | http://www.ech.ch/xmlns/ech-0261/1/                  |
| genus:    | https://agriculture.ld.admin.ch/eCH-0309/1/genus/    |
| schema:   | http://schema.org/                                   |
| xsd:      | http://www.w3.org/2001/XMLSchema#                    |

</div>

# Data Model

The data model describes the TVD data at the semantic, subject-matter
level. It therefore does not cover every field of the TVD interface.
Extensive code lists such as the breeds are not listed. [Annex
D](#sec-appendix-d) shows how the attributes described correspond to the
TVD interface.

<div id="fig-uml">

<img src="../assets/img/uml.png" class="lightbox"
style="width:100.0%" />

Figure 2: UML diagram of the eCH-0309 data model.

</div>

<a href="#fig-uml" class="quarto-xref">Figure 2</a> shows the classes of
the data model and their relationships. Each rectangle represents a
class. The classes list selected attributes with the minimum and the
maximum number of values: `[1..1]` means exactly one value, `[0..1]` at
most one. The arrows describe the relationships between two classes. An
arrow leads from the class that has the relationship to the class being
referred to. It carries the name of the relationship as used in the
tables on the individual classes and in the data. The number applies in
the direction of the arrow: `:animal [1..1]` means that an individual
animal notification refers to exactly one individual animal. No number
is given for the opposite direction; usually there can be any number, so
any number of notifications can refer to one individual animal. Where
the number depends on the livestock species, the diagram shows the
general case; the exact rules are given in the sections on the
individual classes. Several relationships between the same classes are
shown in one arrow. The line with the triangle connects a class to its
superclass, at which the triangle points: a ruminant and an equid are
each an individual animal and have, in addition to the attributes shown,
all attributes of the individual animal. The attributes are described in
the sections on the individual classes, the permitted values of the code
lists in <a href="#sec-code-lists" class="quarto-xref">Section 4</a>.

## Legal unit

A legal unit as defined in eCH-0108 is a legal entity (e.g. a public
limited company or a limited liability company), a partnership (e.g. a
general partnership) or a self-employed natural person that is subject
to the federal act on the business identification number (UIDG) and has
an entry in the UID register. It identifies, for example, the taxable
entity for the tax authorities or the person liable for social insurance
contributions. The legal unit is identified by its UID. The master
system for this data is the FSO’s UID register. The cantonal
agricultural systems take the UID from there and deliver it to AGIS,
from which the TVD obtains the data. The attributes are described in
[eCH-0108](https://ech.ch/sites/default/files/imce/eCH-Dossier/eCH-Dossier_PDF_Publikationen/Hauptdokument/STAN_d_DEF_2023-12-21_eCH-0108_V6.0.0_Unternehmensstammdaten%20Unternehmensregister.pdf),
chapter 3.1. Organisations and persons without a UID are instead given
an organisation number by Identitas AG in the TVD (IdTVD-V Art. 2 let.
e<sup>quater</sup>).

### Overview

<div class="ech-facts">

Class  
[eCH-0261:LegalUnit](http://www.ech.ch/xmlns/ech-0261/1/LegalUnit)

</div>

## Animal keeper

An animal keeper in the sense of the TVD is whoever runs an animal
holding (see Local unit) on their own account and at their own risk
(IdTVD-V Art. 2 let. a). For agricultural animal holdings, this is the
farm manager (Bewirtschafter) of the farm (LBV Arts. 2 and 11a). Because
the TVD uses the broader term of animal holding, animal keepers also
include, for example, operators of slaughterhouses or veterinary clinics
who are not farm managers within the meaning of the LBV. An animal
keeper may be responsible for several animal holdings, e.g. for the
production sites of a year-round farm and for one or more summering
farms.

Responsibility for reporting lies with the animal keeper for all
livestock species except equids. For equids it lies with the owner.

### Overview

<div class="ech-facts">

Class  
[:AnimalKeeper](https://agriculture.ld.admin.ch/eCH-0309/1/AnimalKeeper)

</div>

## Local unit

A local unit as defined in
[eCH-0108](https://ech.ch/sites/default/files/imce/eCH-Dossier/eCH-Dossier_PDF_Publikationen/Hauptdokument/STAN_d_DEF_2023-12-21_eCH-0108_V6.0.0_Unternehmensstammdaten%20Unternehmensregister.pdf),
chapter 1.5, is a facility at a given location where an economic
activity is carried out. It is identified by its BUR number and is
always assigned to a legal unit (or enterprise). It may consist of one
or more buildings, each identified by an EGID. The EGID assigned to the
BUR number refers to «the centre» of the local unit, that is, its main
building.

In the TVD, local units are called «animal holdings». The cantons record
the animal holdings and deliver the data to the agricultural policy
information system AGIS, which is operated by the FOAG (TSV Arts. 7 and
18a). The TVD obtains the data from AGIS (IdTVD-V Art. 12 let. a), and
Identitas AG assigns a TVD number to each animal holding (IdTVD-V Art.
15).

The legal bases define the term animal holding with different scope.
Under the LBV, it covers the stables and facilities for the regular
keeping of animals on a production site or on a summering or communal
pasture farm (LBV Art. 11). The TVD uses the broader term of the TSV
(IdTVD-V Art. 2 let. b). Besides these agricultural animal holdings, it
also covers transhumant herds, livestock trading companies with stables,
veterinary clinics, slaughterhouses, livestock markets and similar
events, non-commercial animal holdings and aquaculture operations (TSV
Art. 6 let. o). The farm type shows which kind of animal holding it is.

An animal holding is therefore not the same as an agricultural farm. A
farm may comprise several production sites (LBV Art. 2 para. 2 and Art.
6). If a production site extends over several cantons, there is one
animal holding per canton (LBV Art. 11 para. 4). Depending on the case,
the local unit with a TVD number is an entire farm (e.g. a year-round
farm or a summering farm), a production site or a separate local unit
with the farm type «animal holding». The TVD does not record which farm
or production site an animal holding belongs to. For evaluations per
farm, the TVD data must therefore be linked with the farm data from AGIS
via the BUR number.

### Overview

<div class="ech-facts">

Class  
[eCH-0261:LocalUnit](http://www.ech.ch/xmlns/ech-0261/1/LocalUnit)

</div>

### Properties

The following table explains some attributes of a local unit by way of
example. The TVD holds further attributes.

<table style="width:99%;">
<colgroup>
<col style="width: 50%" />
<col style="width: 39%" />
<col style="width: 9%" />
</colgroup>
<thead>
<tr>
<th style="text-align: left;">Description</th>
<th style="text-align: left;">Details</th>
<th style="text-align: right;">Cardinality</th>
</tr>
</thead>
<tbody>
<tr>
<td style="text-align: left;"><strong>Animal keeper</strong> (<a
href="https://agriculture.ld.admin.ch/eCH-0309/1/animalKeeper">:animalKeeper</a>):
Animal keeper who runs the local unit. In the TVD, the attribute
«mainUid» holds the UID of the legal unit for this purpose.</td>
<td style="text-align: left;"><ul>
<li>Type: <a href="#sec-nodeshape-animalkeeper">Animal keeper</a></li>
</ul></td>
<td style="text-align: right;">1..1</td>
</tr>
<tr>
<td style="text-align: left;"><strong>TVD number</strong> (<a
href="https://agriculture.ld.admin.ch/eCH-0309/1/tvdNumber">:tvdNumber</a>):
Number under which the TVD keeps the local unit (animal holding). It
complements the BUR number and has seven digits.</td>
<td style="text-align: left;"><ul>
<li>Type: Integer (<a
href="http://www.w3.org/2001/XMLSchema#integer">xsd:integer</a>)</li>
<li>Range: ≥ 1000000, ≤ 9999999</li>
</ul></td>
<td style="text-align: right;">1..1</td>
</tr>
<tr>
<td style="text-align: left;"><strong>Farm type</strong> (<a
href="https://agriculture.ld.admin.ch/eCH-0309/1/farmType">:farmType</a>):
Farm type of the local unit as recorded by the canton. It shows what
kind of animal holding it is.</td>
<td style="text-align: left;"><ul>
<li>Type: <a
href="http://schema.org/CategoryCode">schema:CategoryCode</a>, see code
list <a href="#sec-codelist-farmtype">Farm type</a></li>
</ul></td>
<td style="text-align: right;">1..1</td>
</tr>
<tr>
<td style="text-align: left;"><strong>BVD status</strong> (<a
href="https://agriculture.ld.admin.ch/eCH-0309/1/bvdState">:bvdState</a>):
BVD status of the local unit, for the genus cattle.</td>
<td style="text-align: left;"><ul>
<li>Type: Text (<a
href="http://www.w3.org/2001/XMLSchema#string">xsd:string</a>)</li>
<li>Values: <code>Undefined</code>, <code>Blocked</code>,
<code>AnimalBlocked</code>, <code>NotBlocked</code>,
<code>ConditionalBlocked</code>, <code>BvdFree</code>,
<code>NotBvdFree</code>, <code>NotBvdFreeBlocked</code></li>
</ul></td>
<td style="text-align: right;">0..1</td>
</tr>
<tr>
<td style="text-align: left;"><strong>Footrot status</strong> (<a
href="https://agriculture.ld.admin.ch/eCH-0309/1/footRotState">:footRotState</a>):
Footrot status of the local unit, for the genus sheep.</td>
<td style="text-align: left;"><ul>
<li>Type: Text (<a
href="http://www.w3.org/2001/XMLSchema#string">xsd:string</a>)</li>
<li>Values: <code>Undefined</code>, <code>Free</code>,
<code>NotTested</code>, <code>Blocked</code></li>
</ul></td>
<td style="text-align: right;">0..1</td>
</tr>
</tbody>
</table>

## Individual animal

An individually identified farm animal. In the animal movement database,
animals of the categories cattle, sheep, goats and equids are recorded
as individual animals; they are uniquely identified by their ear tag
number, or by the UELN in the case of equids. No individual animals are
kept for pigs and poultry, only group notifications. Every individual
animal is either a ruminant (cattle, sheep, goat) or an equid; this
class describes the information that applies to both.

### Overview

<div class="ech-facts">

Class  
[:Animal](https://agriculture.ld.admin.ch/eCH-0309/1/Animal)

</div>

### Properties

The following table explains some attributes of an animal by way of
example. The TVD holds further attributes.

<table style="width:99%;">
<colgroup>
<col style="width: 52%" />
<col style="width: 37%" />
<col style="width: 9%" />
</colgroup>
<thead>
<tr>
<th style="text-align: left;">Description</th>
<th style="text-align: left;">Details</th>
<th style="text-align: right;">Cardinality</th>
</tr>
</thead>
<tbody>
<tr>
<td style="text-align: left;"><strong>Mother</strong> (<a
href="https://agriculture.ld.admin.ch/eCH-0309/1/mother">:mother</a>):
An individual animal has at most one mother animal.</td>
<td style="text-align: left;"><ul>
<li>Type: <a href="#sec-nodeshape-animal">Individual animal</a></li>
</ul></td>
<td style="text-align: right;">0..1</td>
</tr>
<tr>
<td style="text-align: left;"><strong>Current location</strong> (<a
href="https://agriculture.ld.admin.ch/eCH-0309/1/currentLocalUnit">:currentLocalUnit</a>):
Local unit on which the animal is currently located</td>
<td style="text-align: left;"><ul>
<li>Type: <a href="#sec-nodeshape-localunit">Local unit</a></li>
</ul></td>
<td style="text-align: right;">0..1</td>
</tr>
<tr>
<td style="text-align: left;"><strong>Identifier</strong> (<a
href="https://agriculture.ld.admin.ch/eCH-0309/1/identifier">:identifier</a>):
Ear tag number, or UELN for equids</td>
<td style="text-align: left;"><ul>
<li>Type: Text (<a
href="http://www.w3.org/2001/XMLSchema#string">xsd:string</a>)</li>
<li>Length: ≤ 15 characters</li>
</ul></td>
<td style="text-align: right;">1..1</td>
</tr>
<tr>
<td style="text-align: left;"><strong>Genus</strong> (<a
href="https://agriculture.ld.admin.ch/eCH-0309/1/genus">:genus</a>)</td>
<td style="text-align: left;"><ul>
<li>Type: <a
href="http://schema.org/CategoryCode">schema:CategoryCode</a>, see code
list <a href="#sec-codelist-genus">Genus</a></li>
</ul></td>
<td style="text-align: right;">1..1</td>
</tr>
<tr>
<td style="text-align: left;"><strong>Gender</strong> (<a
href="https://agriculture.ld.admin.ch/eCH-0309/1/gender">:gender</a>)</td>
<td style="text-align: left;"><ul>
<li>Type: <a
href="http://schema.org/CategoryCode">schema:CategoryCode</a>, see code
list <a href="#sec-codelist-gender">Gender</a></li>
</ul></td>
<td style="text-align: right;">0..1</td>
</tr>
<tr>
<td style="text-align: left;"><strong>Date of birth</strong> (<a
href="https://agriculture.ld.admin.ch/eCH-0309/1/dateOfBirth">:dateOfBirth</a>)</td>
<td style="text-align: left;"><ul>
<li>Type: Date (<a
href="http://www.w3.org/2001/XMLSchema#date">xsd:date</a>)</li>
</ul></td>
<td style="text-align: right;">0..1</td>
</tr>
<tr>
<td style="text-align: left;"><strong>Date of death</strong> (<a
href="https://agriculture.ld.admin.ch/eCH-0309/1/dateOfDeath">:dateOfDeath</a>)</td>
<td style="text-align: left;"><ul>
<li>Type: Date (<a
href="http://www.w3.org/2001/XMLSchema#date">xsd:date</a>)</li>
</ul></td>
<td style="text-align: right;">0..1</td>
</tr>
<tr>
<td style="text-align: left;"><strong>Castrated</strong> (<a
href="https://agriculture.ld.admin.ch/eCH-0309/1/castrated">:castrated</a>):
Whether the animal is castrated. Only for cattle and equids.</td>
<td style="text-align: left;"><ul>
<li>Type: Boolean (<a
href="http://www.w3.org/2001/XMLSchema#boolean">xsd:boolean</a>)</li>
</ul></td>
<td style="text-align: right;">0..1</td>
</tr>
<tr>
<td style="text-align: left;"><strong>Name</strong> (<a
href="https://agriculture.ld.admin.ch/eCH-0309/1/name">:name</a>): Name
of the animal</td>
<td style="text-align: left;"><ul>
<li>Type: Text (<a
href="http://www.w3.org/2001/XMLSchema#string">xsd:string</a>)</li>
</ul></td>
<td style="text-align: right;">0..1</td>
</tr>
<tr>
<td style="text-align: left;"><strong>Breed</strong> (<a
href="https://agriculture.ld.admin.ch/eCH-0309/1/breed">:breed</a>):
Breed of the animal. The TVD keeps a code list of its own for each
livestock species, with several dozen to around 200 breeds. These values
are not listed in this document; the TVD code lists are
authoritative.</td>
<td style="text-align: left;"><ul>
<li>Type: Text (<a
href="http://www.w3.org/2001/XMLSchema#string">xsd:string</a>)</li>
</ul></td>
<td style="text-align: right;">0..1</td>
</tr>
</tbody>
</table>

### Rules

Castrated is recorded only for cattle and equids, not for sheep and
goats.

Every individual animal is either a ruminant or an equid.

## Ruminant

Subclass of the class individual animal for animals of the genera
cattle, sheep and goats. All attributes of the class individual animal
also apply to ruminants; this class describes the additional information
that is not recorded for equids.

### Overview

<div class="ech-facts">

Class  
[:Ruminant](https://agriculture.ld.admin.ch/eCH-0309/1/Ruminant)

</div>

### Properties

<table style="width:99%;">
<colgroup>
<col style="width: 48%" />
<col style="width: 42%" />
<col style="width: 7%" />
</colgroup>
<thead>
<tr>
<th style="text-align: left;">Description</th>
<th style="text-align: left;">Details</th>
<th style="text-align: right;">Cardinality</th>
</tr>
</thead>
<tbody>
<tr>
<td style="text-align: left;"><strong>Father</strong> (<a
href="https://agriculture.ld.admin.ch/eCH-0309/1/father">:father</a>): A
ruminant has at most one father animal.</td>
<td style="text-align: left;"><ul>
<li>Type: <a href="#sec-nodeshape-ruminant">Ruminant</a></li>
</ul></td>
<td style="text-align: right;">0..1</td>
</tr>
<tr>
<td style="text-align: left;"><strong>Genus</strong> (<a
href="https://agriculture.ld.admin.ch/eCH-0309/1/genus">:genus</a>)</td>
<td style="text-align: left;"><ul>
<li>Values:
<ul>
<li>Cattle (<a
href="https://agriculture.ld.admin.ch/eCH-0309/1/genus/Cattle">genus:Cattle</a>)</li>
<li>Sheep (<a
href="https://agriculture.ld.admin.ch/eCH-0309/1/genus/Sheep">genus:Sheep</a>)</li>
<li>Goat (<a
href="https://agriculture.ld.admin.ch/eCH-0309/1/genus/Goat">genus:Goat</a>)</li>
</ul></li>
</ul></td>
<td style="text-align: right;">1..1</td>
</tr>
<tr>
<td style="text-align: left;"><strong>Animal history state</strong> (<a
href="https://agriculture.ld.admin.ch/eCH-0309/1/historyState">:historyState</a>):
State of the animal history at the date of the query.</td>
<td style="text-align: left;"><ul>
<li>Type: <a
href="http://schema.org/CategoryCode">schema:CategoryCode</a>, see code
list <a href="#sec-codelist-animalhistorystate">Animal history
state</a></li>
</ul></td>
<td style="text-align: right;">1..1</td>
</tr>
<tr>
<td style="text-align: left;"><strong>Type of use</strong> (<a
href="https://agriculture.ld.admin.ch/eCH-0309/1/typeOfUse">:typeOfUse</a>)</td>
<td style="text-align: left;"><ul>
<li>Type: <a
href="http://schema.org/CategoryCode">schema:CategoryCode</a>, see code
list <a href="#sec-codelist-animaltypeofuse">Type of use (cattle, sheep,
goats)</a></li>
</ul></td>
<td style="text-align: right;">0..1</td>
</tr>
<tr>
<td style="text-align: left;"><strong>LSD vaccination status</strong>
(<a
href="https://agriculture.ld.admin.ch/eCH-0309/1/lsdVaccinationState">:lsdVaccinationState</a>):
Vaccination status against lumpy skin disease (LSD). Only for
cattle.</td>
<td style="text-align: left;"><ul>
<li>Type: Text (<a
href="http://www.w3.org/2001/XMLSchema#string">xsd:string</a>)</li>
<li>Values: <code>Undefined</code>, <code>Vaccinated</code></li>
</ul></td>
<td style="text-align: right;">0..1</td>
</tr>
<tr>
<td style="text-align: left;"><strong>LSD vaccination date</strong> (<a
href="https://agriculture.ld.admin.ch/eCH-0309/1/lsdVaccinationDate">:lsdVaccinationDate</a>):
Date of the vaccination against lumpy skin disease (LSD). Only for
cattle.</td>
<td style="text-align: left;"><ul>
<li>Type: Date (<a
href="http://www.w3.org/2001/XMLSchema#date">xsd:date</a>)</li>
</ul></td>
<td style="text-align: right;">0..1</td>
</tr>
</tbody>
</table>

### Rules

The LSD vaccination status and date are recorded only for cattle, not
for sheep and goats.

## Equid

Subclass of the class individual animal for animals of the equid genus
(horse, mule, hinny, donkey). All attributes of the class individual
animal also apply to equids; this class describes only the additional,
equid-specific information. For equids, responsibility for reporting
lies with the owner rather than with the animal keeper. An owner is the
legal unit that owns equids; the term is used for equid owners only.

### Overview

<div class="ech-facts">

Class  
[:Equid](https://agriculture.ld.admin.ch/eCH-0309/1/Equid)

</div>

### Properties

<table style="width:99%;">
<colgroup>
<col style="width: 49%" />
<col style="width: 41%" />
<col style="width: 8%" />
</colgroup>
<thead>
<tr>
<th style="text-align: left;">Description</th>
<th style="text-align: left;">Details</th>
<th style="text-align: right;">Cardinality</th>
</tr>
</thead>
<tbody>
<tr>
<td style="text-align: left;"><strong>Owner</strong> (<a
href="https://agriculture.ld.admin.ch/eCH-0309/1/owner">:owner</a>): The
legal unit that owns the equid. For equids, responsibility for reporting
lies with the owner rather than with the animal keeper.</td>
<td style="text-align: left;"><ul>
<li>Type: <a href="#sec-nodeshape-legalunit">Legal unit</a></li>
</ul></td>
<td style="text-align: right;">1..1</td>
</tr>
<tr>
<td style="text-align: left;"><strong>Genetic mother</strong> (<a
href="https://agriculture.ld.admin.ch/eCH-0309/1/geneticMother">:geneticMother</a>):
An equid has at most one genetic mother.</td>
<td style="text-align: left;"><ul>
<li>Type: <a href="#sec-nodeshape-equid">Equid</a></li>
</ul></td>
<td style="text-align: right;">0..1</td>
</tr>
<tr>
<td style="text-align: left;"><strong>Genus</strong> (<a
href="https://agriculture.ld.admin.ch/eCH-0309/1/genus">:genus</a>)</td>
<td style="text-align: left;"><ul>
<li>Required value: <a
href="https://agriculture.ld.admin.ch/eCH-0309/1/genus/Equid">genus:Equid</a></li>
</ul></td>
<td style="text-align: right;">1..1</td>
</tr>
<tr>
<td style="text-align: left;"><strong>Withers class</strong> (<a
href="https://agriculture.ld.admin.ch/eCH-0309/1/withersClass">:withersClass</a>)</td>
<td style="text-align: left;"><ul>
<li>Type: <a
href="http://schema.org/CategoryCode">schema:CategoryCode</a>, see code
list <a href="#sec-codelist-equidwithersclass">Withers class</a></li>
</ul></td>
<td style="text-align: right;">1..1</td>
</tr>
<tr>
<td style="text-align: left;"><strong>Notification state</strong> (<a
href="https://agriculture.ld.admin.ch/eCH-0309/1/notificationState">:notificationState</a>):
Equids carry a notification state of their own instead of the animal
history state.</td>
<td style="text-align: left;"><ul>
<li>Type: <a
href="http://schema.org/CategoryCode">schema:CategoryCode</a>, see code
list <a href="#sec-codelist-equidnotificationstate">Equid notification
state</a></li>
</ul></td>
<td style="text-align: right;">1..1</td>
</tr>
<tr>
<td style="text-align: left;"><strong>Type of use</strong> (<a
href="https://agriculture.ld.admin.ch/eCH-0309/1/typeOfEquidUsage">:typeOfEquidUsage</a>):
Equids use a code list of their own: companion animal or farm
animal.</td>
<td style="text-align: left;"><ul>
<li>Type: <a
href="http://schema.org/CategoryCode">schema:CategoryCode</a>, see code
list <a href="#sec-codelist-equidtypeofusage">Type of use
(equids)</a></li>
</ul></td>
<td style="text-align: right;">1..1</td>
</tr>
<tr>
<td style="text-align: left;"><strong>Equid species</strong> (<a
href="https://agriculture.ld.admin.ch/eCH-0309/1/species">:species</a>)</td>
<td style="text-align: left;"><ul>
<li>Type: <a
href="http://schema.org/CategoryCode">schema:CategoryCode</a>, see code
list <a href="#sec-codelist-equidspecies">Equid species</a></li>
</ul></td>
<td style="text-align: right;">1..1</td>
</tr>
<tr>
<td style="text-align: left;"><strong>Microchip number</strong> (<a
href="https://agriculture.ld.admin.ch/eCH-0309/1/microchipNumber">:microchipNumber</a>):
Number of the implanted microchip, through which the equid can be
identified in addition to the UELN</td>
<td style="text-align: left;"><ul>
<li>Type: Text (<a
href="http://www.w3.org/2001/XMLSchema#string">xsd:string</a>)</li>
</ul></td>
<td style="text-align: right;">0..1</td>
</tr>
<tr>
<td style="text-align: left;"><strong>Place of birth</strong> (<a
href="https://agriculture.ld.admin.ch/eCH-0309/1/placeOfBirth">:placeOfBirth</a>):
Place where the equid was born, as free text (e.g. the name of a
locality or field). For ruminants, the place of birth follows from the
local unit of the birth notification.</td>
<td style="text-align: left;"><ul>
<li>Type: Text (<a
href="http://www.w3.org/2001/XMLSchema#string">xsd:string</a>)</li>
</ul></td>
<td style="text-align: right;">0..1</td>
</tr>
</tbody>
</table>

## Individual animal notification

An event concerning an individual animal. Events comprise movement
notifications, notifications of basic data, changes to individual
attributes of the basic data as well as final notifications. For
ruminants, a notification always refers to the local unit at which the
event took place and may in addition state the local unit of origin; it
is reported by the authorised persons of the animal holding. For equids,
responsibility for reporting lies with the owner: a notification always
refers to the responsible equid owner, and a local unit is not given in
every case.

### Overview

<div class="ech-facts">

Class  
[:AnimalNotification](https://agriculture.ld.admin.ch/eCH-0309/1/AnimalNotification)

</div>

### Properties

<table style="width:99%;">
<colgroup>
<col style="width: 53%" />
<col style="width: 37%" />
<col style="width: 9%" />
</colgroup>
<thead>
<tr>
<th style="text-align: left;">Description</th>
<th style="text-align: left;">Details</th>
<th style="text-align: right;">Cardinality</th>
</tr>
</thead>
<tbody>
<tr>
<td style="text-align: left;"><strong>Individual animal</strong> (<a
href="https://agriculture.ld.admin.ch/eCH-0309/1/animal">:animal</a>):
Individual animal the notification refers to. There is at least one
notification for every individual animal, e.g. the birth, the import or
an arrival.</td>
<td style="text-align: left;"><ul>
<li>Type: <a href="#sec-nodeshape-animal">Individual animal</a></li>
</ul></td>
<td style="text-align: right;">1..1</td>
</tr>
<tr>
<td style="text-align: left;"><strong>Local unit</strong> (<a
href="https://agriculture.ld.admin.ch/eCH-0309/1/localUnit">:localUnit</a>):
BUR number of the local unit to which the notification refers. Mandatory
for ruminants, optional for equids.</td>
<td style="text-align: left;"><ul>
<li>Type: <a href="#sec-nodeshape-localunit">Local unit</a></li>
</ul></td>
<td style="text-align: right;">0..1</td>
</tr>
<tr>
<td style="text-align: left;"><strong>Origin</strong> (<a
href="https://agriculture.ld.admin.ch/eCH-0309/1/originLocalUnit">:originLocalUnit</a>):
BUR number of the local unit the animal comes from</td>
<td style="text-align: left;"><ul>
<li>Type: <a href="#sec-nodeshape-localunit">Local unit</a></li>
</ul></td>
<td style="text-align: right;">0..1</td>
</tr>
<tr>
<td style="text-align: left;"><strong>ID</strong> (<a
href="https://agriculture.ld.admin.ch/eCH-0309/1/id">:id</a>): Unique
identifier of the movement, assigned by the system.</td>
<td style="text-align: left;"><ul>
<li>Type: Text (<a
href="http://www.w3.org/2001/XMLSchema#string">xsd:string</a>)</li>
</ul></td>
<td style="text-align: right;">1..1</td>
</tr>
<tr>
<td style="text-align: left;"><strong>Owner</strong> (<a
href="https://agriculture.ld.admin.ch/eCH-0309/1/owner">:owner</a>):
Equid owner responsible for the notification. Only for equids, for which
it is mandatory.</td>
<td style="text-align: left;"><ul>
<li>Type: <a href="#sec-nodeshape-legalunit">Legal unit</a></li>
</ul></td>
<td style="text-align: right;">0..1</td>
</tr>
<tr>
<td style="text-align: left;"><strong>Genus</strong> (<a
href="https://agriculture.ld.admin.ch/eCH-0309/1/genus">:genus</a>)</td>
<td style="text-align: left;"><ul>
<li>Type: <a
href="http://schema.org/CategoryCode">schema:CategoryCode</a>, see code
list <a href="#sec-codelist-genus">Genus</a></li>
</ul></td>
<td style="text-align: right;">1..1</td>
</tr>
<tr>
<td style="text-align: left;"><strong>Notification type</strong> (<a
href="https://agriculture.ld.admin.ch/eCH-0309/1/notificationType">:notificationType</a>)</td>
<td style="text-align: left;"><ul>
<li>Type: <a
href="http://schema.org/CategoryCode">schema:CategoryCode</a>, see code
list <a href="#sec-codelist-notificationtype">Notification type</a></li>
</ul></td>
<td style="text-align: right;">1..1</td>
</tr>
<tr>
<td style="text-align: left;"><strong>Event date</strong> (<a
href="https://agriculture.ld.admin.ch/eCH-0309/1/eventDate">:eventDate</a>):
Date on which the event took place</td>
<td style="text-align: left;"><ul>
<li>Type: Date (<a
href="http://www.w3.org/2001/XMLSchema#date">xsd:date</a>)</li>
</ul></td>
<td style="text-align: right;">1..1</td>
</tr>
<tr>
<td style="text-align: left;"><strong>Notification date</strong> (<a
href="https://agriculture.ld.admin.ch/eCH-0309/1/notificationDate">:notificationDate</a>):
Date on which the event was reported</td>
<td style="text-align: left;"><ul>
<li>Type: Date (<a
href="http://www.w3.org/2001/XMLSchema#date">xsd:date</a>)</li>
</ul></td>
<td style="text-align: right;">1..1</td>
</tr>
</tbody>
</table>

### Rules

A notification about a ruminant refers to exactly one local unit and
states no owner.

A notification about an equid refers to exactly one equid owner.

## Group notification

A group notification is an event concerning a group of animals that
cannot be identified individually. Group notifications are recorded for
animals of the livestock species pigs and poultry. The individuals of
such a group are therefore not known. A notification always refers to
the local unit where the event took place. Events are reported by the
persons authorised to report for the local unit. They comprise housing
notifications for poultry, movement notifications for pigs, and
slaughter notifications for pigs (by head) and poultry groups (in kg).

### Overview

<div class="ech-facts">

Class  
[:GroupNotification](https://agriculture.ld.admin.ch/eCH-0309/1/GroupNotification)

</div>

### Properties

<table style="width:99%;">
<colgroup>
<col style="width: 52%" />
<col style="width: 37%" />
<col style="width: 9%" />
</colgroup>
<thead>
<tr>
<th style="text-align: left;">Description</th>
<th style="text-align: left;">Details</th>
<th style="text-align: right;">Cardinality</th>
</tr>
</thead>
<tbody>
<tr>
<td style="text-align: left;"><strong>Local unit</strong> (<a
href="https://agriculture.ld.admin.ch/eCH-0309/1/localUnit">:localUnit</a>):
BUR number of the local unit</td>
<td style="text-align: left;"><ul>
<li>Type: <a href="#sec-nodeshape-localunit">Local unit</a></li>
</ul></td>
<td style="text-align: right;">1..1</td>
</tr>
<tr>
<td style="text-align: left;"><strong>Origin</strong> (<a
href="https://agriculture.ld.admin.ch/eCH-0309/1/originLocalUnit">:originLocalUnit</a>):
BUR number of the local unit the animal comes from</td>
<td style="text-align: left;"><ul>
<li>Type: <a href="#sec-nodeshape-localunit">Local unit</a></li>
</ul></td>
<td style="text-align: right;">0..1</td>
</tr>
<tr>
<td style="text-align: left;"><strong>ID</strong> (<a
href="https://agriculture.ld.admin.ch/eCH-0309/1/id">:id</a>):
Identifier of the movement, unique per livestock species and assigned by
the system.</td>
<td style="text-align: left;"><ul>
<li>Type: Text (<a
href="http://www.w3.org/2001/XMLSchema#string">xsd:string</a>)</li>
</ul></td>
<td style="text-align: right;">1..1</td>
</tr>
<tr>
<td style="text-align: left;"><strong>Genus</strong> (<a
href="https://agriculture.ld.admin.ch/eCH-0309/1/genus">:genus</a>)</td>
<td style="text-align: left;"><ul>
<li>Type: <a
href="http://schema.org/CategoryCode">schema:CategoryCode</a>, see code
list <a href="#sec-codelist-genus">Genus</a></li>
</ul></td>
<td style="text-align: right;">1..1</td>
</tr>
<tr>
<td style="text-align: left;"><strong>Group information</strong> (<a
href="https://agriculture.ld.admin.ch/eCH-0309/1/groupInformation">:groupInformation</a>):
Only for poultry, not for pigs: group information must be given for
housing notifications.</td>
<td style="text-align: left;"><ul>
<li>Type: Text (<a
href="http://www.w3.org/2001/XMLSchema#string">xsd:string</a>)</li>
</ul></td>
<td style="text-align: right;">0..1</td>
</tr>
<tr>
<td style="text-align: left;"><strong>Notification type</strong> (<a
href="https://agriculture.ld.admin.ch/eCH-0309/1/notificationType">:notificationType</a>)</td>
<td style="text-align: left;"><ul>
<li>Type: <a
href="http://schema.org/CategoryCode">schema:CategoryCode</a>, see code
list <a href="#sec-codelist-notificationtype">Notification type</a></li>
</ul></td>
<td style="text-align: right;">1..1</td>
</tr>
<tr>
<td style="text-align: left;"><strong>Event date</strong> (<a
href="https://agriculture.ld.admin.ch/eCH-0309/1/eventDate">:eventDate</a>):
Date on which the event took place</td>
<td style="text-align: left;"><ul>
<li>Type: Date (<a
href="http://www.w3.org/2001/XMLSchema#date">xsd:date</a>)</li>
</ul></td>
<td style="text-align: right;">1..1</td>
</tr>
<tr>
<td style="text-align: left;"><strong>Notification date</strong> (<a
href="https://agriculture.ld.admin.ch/eCH-0309/1/notificationDate">:notificationDate</a>):
Date on which the event was reported</td>
<td style="text-align: left;"><ul>
<li>Type: Date (<a
href="http://www.w3.org/2001/XMLSchema#date">xsd:date</a>)</li>
</ul></td>
<td style="text-align: right;">1..1</td>
</tr>
<tr>
<td style="text-align: left;"><strong>Number</strong> (<a
href="https://agriculture.ld.admin.ch/eCH-0309/1/count">:count</a>):
Number of animals moved in one movement (pigs/poultry)</td>
<td style="text-align: left;"><ul>
<li>Type: Integer (<a
href="http://www.w3.org/2001/XMLSchema#integer">xsd:integer</a>)</li>
</ul></td>
<td style="text-align: right;">0..1</td>
</tr>
<tr>
<td style="text-align: left;"><strong>Weight</strong> (<a
href="https://agriculture.ld.admin.ch/eCH-0309/1/weight">:weight</a>):
Only for poultry: total weight of the animal group in kg for slaughter
notifications. Slaughterings of pigs are notified in head (count).</td>
<td style="text-align: left;"><ul>
<li>Type: Integer (<a
href="http://www.w3.org/2001/XMLSchema#integer">xsd:integer</a>)</li>
</ul></td>
<td style="text-align: right;">0..1</td>
</tr>
<tr>
<td style="text-align: left;"><strong>Type of use</strong> (<a
href="https://agriculture.ld.admin.ch/eCH-0309/1/typeOfUse">:typeOfUse</a>):
Type of use of the animal group (for individual animals it is held on
the class «Einzeltier»)</td>
<td style="text-align: left;"><ul>
<li>Type: <a
href="http://schema.org/CategoryCode">schema:CategoryCode</a>, see code
list <a href="#sec-codelist-animaltypeofuse">Type of use (cattle, sheep,
goats)</a></li>
</ul></td>
<td style="text-align: right;">0..1</td>
</tr>
<tr>
<td style="text-align: left;"><strong>Age</strong> (<a
href="https://agriculture.ld.admin.ch/eCH-0309/1/age">:age</a>): Only
for poultry, not for pigs: the age must be given in weeks for housing
notifications.</td>
<td style="text-align: left;"><ul>
<li>Type: Integer (<a
href="http://www.w3.org/2001/XMLSchema#integer">xsd:integer</a>)</li>
</ul></td>
<td style="text-align: right;">0..1</td>
</tr>
</tbody>
</table>

## Stay

The period during which an individual animal is located on a local unit.
The TVD derives stays from arrival and departure notifications. Taken in
sequence, they form an animal’s history, as needed for instance to trace
animals in the event of a disease outbreak. A stay without a date of
departure is still ongoing. For equids, a stay may be abroad; in that
case no local unit is given.

### Overview

<div class="ech-facts">

Class  
[:Stay](https://agriculture.ld.admin.ch/eCH-0309/1/Stay)

</div>

### Properties

<table style="width:99%;">
<colgroup>
<col style="width: 50%" />
<col style="width: 39%" />
<col style="width: 9%" />
</colgroup>
<thead>
<tr>
<th style="text-align: left;">Description</th>
<th style="text-align: left;">Details</th>
<th style="text-align: right;">Cardinality</th>
</tr>
</thead>
<tbody>
<tr>
<td style="text-align: left;"><strong>Individual animal</strong> (<a
href="https://agriculture.ld.admin.ch/eCH-0309/1/animal">:animal</a>):
Individual animal that stays on the local unit</td>
<td style="text-align: left;"><ul>
<li>Type: <a href="#sec-nodeshape-animal">Individual animal</a></li>
</ul></td>
<td style="text-align: right;">1..1</td>
</tr>
<tr>
<td style="text-align: left;"><strong>Local unit</strong> (<a
href="https://agriculture.ld.admin.ch/eCH-0309/1/localUnit">:localUnit</a>):
Local unit on which the animal stays. Missing for a stay abroad.</td>
<td style="text-align: left;"><ul>
<li>Type: <a href="#sec-nodeshape-localunit">Local unit</a></li>
</ul></td>
<td style="text-align: right;">0..1</td>
</tr>
<tr>
<td style="text-align: left;"><strong>Date of arrival</strong> (<a
href="https://agriculture.ld.admin.ch/eCH-0309/1/dateOfArrival">:dateOfArrival</a>):
Date on which the animal arrived on the local unit</td>
<td style="text-align: left;"><ul>
<li>Type: Date (<a
href="http://www.w3.org/2001/XMLSchema#date">xsd:date</a>)</li>
</ul></td>
<td style="text-align: right;">1..1</td>
</tr>
<tr>
<td style="text-align: left;"><strong>Date of departure</strong> (<a
href="https://agriculture.ld.admin.ch/eCH-0309/1/dateOfLeaving">:dateOfLeaving</a>):
Date on which the animal left the local unit. If it is missing, the
animal is still there.</td>
<td style="text-align: left;"><ul>
<li>Type: Date (<a
href="http://www.w3.org/2001/XMLSchema#date">xsd:date</a>)</li>
</ul></td>
<td style="text-align: right;">0..1</td>
</tr>
<tr>
<td style="text-align: left;"><strong>Abroad</strong> (<a
href="https://agriculture.ld.admin.ch/eCH-0309/1/abroad">:abroad</a>):
Only for equids: states whether the equid was abroad during the
stay</td>
<td style="text-align: left;"><ul>
<li>Type: Boolean (<a
href="http://www.w3.org/2001/XMLSchema#boolean">xsd:boolean</a>)</li>
</ul></td>
<td style="text-align: right;">0..1</td>
</tr>
</tbody>
</table>

# Code lists

The following code lists define the permitted values of the
corresponding attributes of the data model
(<a href="#sec-data-model" class="quarto-xref">Section 3</a>). Each code
list is modelled as a `schema:CategoryCodeSet` and each of its values as
a `schema:CategoryCode`. How the codes correspond to the enums of the
TVD interface is shown in [Annex D](#sec-appendix-d).

## Animal history state

State of the history of an individual animal on the query date. Not
relevant for equids.

<div id="tbl-codelist-animalhistorystate">

Table 2: Values of the code list Animal history state.

| Code | Name | Description |
|:---|:---|:---|
| [`Lost`](https://agriculture.ld.admin.ch/eCH-0309/1/animalhistorystate/Lost) | Lost | The whereabouts of the animal are unknown |
| [`NotDefined`](https://agriculture.ld.admin.ch/eCH-0309/1/animalhistorystate/NotDefined) | Not defined | No status has been set for the animal history |
| [`NotOk`](https://agriculture.ld.admin.ch/eCH-0309/1/animalhistorystate/NotOk) | Not ok | The animal history contains errors or gaps |
| [`Ok`](https://agriculture.ld.admin.ch/eCH-0309/1/animalhistorystate/Ok) | Ok | The animal history is complete and correct |
| [`TemporaryOk`](https://agriculture.ld.admin.ch/eCH-0309/1/animalhistorystate/TemporaryOk) | Temporary ok | The animal history is provisionally considered correct |

</div>

## Equid notification state

State of the notifications about an equid: whether a change of location
or a transfer of ownership is still pending.

<div id="tbl-codelist-equidnotificationstate">

Table 3: Values of the code list Equid notification state.

| Code | Name | Description |
|:---|:---|:---|
| [`LocationChangeAndAcquisitionPending`](https://agriculture.ld.admin.ch/eCH-0309/1/equidnotificationstate/LocationChangeAndAcquisitionPending) | Change of location and transfer of ownership pending | Notifications of a change of location and of a transfer of ownership have not yet been completed |
| [`LocationChangePending`](https://agriculture.ld.admin.ch/eCH-0309/1/equidnotificationstate/LocationChangePending) | Change of location pending | A notification of a change of location has not yet been completed |
| [`Ok`](https://agriculture.ld.admin.ch/eCH-0309/1/equidnotificationstate/Ok) | OK | No notification is pending for the equid |
| [`OwnershipAcquisitionPending`](https://agriculture.ld.admin.ch/eCH-0309/1/equidnotificationstate/OwnershipAcquisitionPending) | Transfer of ownership pending | A notification of a transfer of ownership has not yet been completed |

</div>

## Equid species

Classification of equids into horse, donkey and the two crosses mule and
hinny.

<div id="tbl-codelist-equidspecies">

Table 4: Values of the code list Equid species.

| Code | Name | Description |
|:---|:---|:---|
| [`Donkey`](https://agriculture.ld.admin.ch/eCH-0309/1/equidspecies/Donkey) | Donkey | Domestic donkey (Equus asinus) |
| [`Hinny`](https://agriculture.ld.admin.ch/eCH-0309/1/equidspecies/Hinny) | Hinny | Cross between a male horse and a female donkey |
| [`Horse`](https://agriculture.ld.admin.ch/eCH-0309/1/equidspecies/Horse) | Horse | Domestic horse (Equus caballus) |
| [`Mule`](https://agriculture.ld.admin.ch/eCH-0309/1/equidspecies/Mule) | Mule | Cross between a male donkey and a female horse |

</div>

## Farm type

Farm types that a local unit with a TVD number can have.

<div id="tbl-codelist-farmtype">

Table 5: Values of the code list Farm type.

| Code | Name | Description |
|:---|:---|:---|
| [`0`](https://agriculture.ld.admin.ch/eCH-0309/1/farmtype/0) | Unknown | Code of the TVD interface for an unknown farm type |
| [`1`](https://agriculture.ld.admin.ch/eCH-0309/1/farmtype/1) | Year-round farm | Farm within the meaning of LBV Art. 6 |
| [`2`](https://agriculture.ld.admin.ch/eCH-0309/1/farmtype/2) | Production site | Production site within the meaning of LBV Art. 6 para. 2 |
| [`4`](https://agriculture.ld.admin.ch/eCH-0309/1/farmtype/4) | Communal pasture farm | Communal pasture farm within the meaning of LBV Art. 8 |
| [`5`](https://agriculture.ld.admin.ch/eCH-0309/1/farmtype/5) | Summering farm | Summering farm within the meaning of LBV Art. 9 |
| [`6`](https://agriculture.ld.admin.ch/eCH-0309/1/farmtype/6) | Farm community | Farm community within the meaning of LBV Art. 10 |
| [`9`](https://agriculture.ld.admin.ch/eCH-0309/1/farmtype/9) | Livestock trading company with stables and facilities for keeping animals | Animal holding within the meaning of TSV Art. 6 let. o no. 3 |
| [`10`](https://agriculture.ld.admin.ch/eCH-0309/1/farmtype/10) | Transhumant herd | Animal holding within the meaning of TSV Art. 6 let. o no. 2 |
| [`11`](https://agriculture.ld.admin.ch/eCH-0309/1/farmtype/11) | Veterinary clinic | Animal holding within the meaning of TSV Art. 6 let. o no. 3 |
| [`12`](https://agriculture.ld.admin.ch/eCH-0309/1/farmtype/12) | Slaughterhouse | Animal holding within the meaning of TSV Art. 6 let. o no. 3 |
| [`13`](https://agriculture.ld.admin.ch/eCH-0309/1/farmtype/13) | Livestock market, livestock auction, livestock show and similar event | Animal holding within the meaning of TSV Art. 6 let. o no. 4 |
| [`14`](https://agriculture.ld.admin.ch/eCH-0309/1/farmtype/14) | Farm branch community | Farm branch community within the meaning of LBV Art. 12 |
| [`15`](https://agriculture.ld.admin.ch/eCH-0309/1/farmtype/15) | Non-commercial animal holding | Animal holding within the meaning of TSV Art. 6 let. o no. 5 |
| [`20`](https://agriculture.ld.admin.ch/eCH-0309/1/farmtype/20) | Animal holding | Animal holding within the meaning of LBV Art. 11 |

</div>

## Gender

Sex of an individual animal.

<div id="tbl-codelist-gender">

Table 6: Values of the code list Gender.

| Code | Name | Description |
|:---|:---|:---|
| [`Female`](https://agriculture.ld.admin.ch/eCH-0309/1/gender/Female) | Female | Female animal |
| [`Male`](https://agriculture.ld.admin.ch/eCH-0309/1/gender/Male) | Male | Male animal |

</div>

## Genus

Livestock species whose animals are registered in the TVD and whose
movements are notified.

<div id="tbl-codelist-genus">

Table 7: Values of the code list Genus.

| Code | Name | Description |
|:---|:---|:---|
| [`Cattle`](https://agriculture.ld.admin.ch/eCH-0309/1/genus/Cattle) | Cattle | Animals of the genus *Bos* and water buffalo (*Bubalus bubalis*) |
| [`Equid`](https://agriculture.ld.admin.ch/eCH-0309/1/genus/Equid) | Equid | Animals of the horse family (horse, mule, hinny, donkey) |
| [`Goat`](https://agriculture.ld.admin.ch/eCH-0309/1/genus/Goat) | Goat | Domestic goats |
| [`Pig`](https://agriculture.ld.admin.ch/eCH-0309/1/genus/Pig) | Pig | Domestic pigs |
| [`Poultry`](https://agriculture.ld.admin.ch/eCH-0309/1/genus/Poultry) | Poultry | Domestic poultry, e.g. chickens, turkeys, ducks and geese |
| [`Sheep`](https://agriculture.ld.admin.ch/eCH-0309/1/genus/Sheep) | Sheep | Domestic sheep |

</div>

## Notification type

Type of a notification about an individual animal, e.g. a movement, a
birth or a slaughter.

<div id="tbl-codelist-notificationtype">

Table 8: Values of the code list Notification type.

| Code | Name | Description |
|:---|:---|:---|
| [`Arrival`](https://agriculture.ld.admin.ch/eCH-0309/1/notificationtype/Arrival) | Arrival | Not for equids |
| [`Birth`](https://agriculture.ld.admin.ch/eCH-0309/1/notificationtype/Birth) | Birth | Live birth of an animal |
| [`DayStay`](https://agriculture.ld.admin.ch/eCH-0309/1/notificationtype/DayStay) | Day stay | Not for equids |
| [`DeathBirth`](https://agriculture.ld.admin.ch/eCH-0309/1/notificationtype/DeathBirth) | Stillbirth | Not for equids |
| [`Deceased`](https://agriculture.ld.admin.ch/eCH-0309/1/notificationtype/Deceased) | Death | For equids: euthanasia |
| [`Export`](https://agriculture.ld.admin.ch/eCH-0309/1/notificationtype/Export) | Export | For equids: change of location abroad |
| [`FirstRegistration`](https://agriculture.ld.admin.ch/eCH-0309/1/notificationtype/FirstRegistration) | First registration | For sheep and goats only |
| [`Import`](https://agriculture.ld.admin.ch/eCH-0309/1/notificationtype/Import) | Import | Import of an animal from abroad |
| [`ImportAfterExport`](https://agriculture.ld.admin.ch/eCH-0309/1/notificationtype/ImportAfterExport) | Import after export | Not for equids |
| [`Leaving`](https://agriculture.ld.admin.ch/eCH-0309/1/notificationtype/Leaving) | Departure | Not for equids |
| [`LocationChange`](https://agriculture.ld.admin.ch/eCH-0309/1/notificationtype/LocationChange) | Change of location | For equids only |
| [`OnFarmSlaughter`](https://agriculture.ld.admin.ch/eCH-0309/1/notificationtype/OnFarmSlaughter) | On-farm slaughter | Not for equids |
| [`Slaughter`](https://agriculture.ld.admin.ch/eCH-0309/1/notificationtype/Slaughter) | Slaughter | Slaughter in a slaughterhouse |

</div>

## Type of use (cattle, sheep, goats)

Type of use of cattle, sheep and goats.

<div id="tbl-codelist-animaltypeofuse">

Table 9: Values of the code list Type of use (cattle, sheep, goats).

| Code | Name | Description |
|:---|:---|:---|
| [`Milk`](https://agriculture.ld.admin.ch/eCH-0309/1/animaltypeofuse/Milk) | Milk | Dairy cows, sheep and goats |
| [`Other`](https://agriculture.ld.admin.ch/eCH-0309/1/animaltypeofuse/Other) | Other | Any use other than milk production, e.g. meat production |

</div>

## Type of use (equids)

Type of use of an equid; it determines whether the equid may be
slaughtered for food production.

<div id="tbl-codelist-equidtypeofusage">

Table 10: Values of the code list Type of use (equids).

| Code | Name | Description |
|:---|:---|:---|
| [`CompanionAnimal`](https://agriculture.ld.admin.ch/eCH-0309/1/equidtypeofusage/CompanionAnimal) | Companion animal | Equid that must not be slaughtered for food production |
| [`FarmAnimal`](https://agriculture.ld.admin.ch/eCH-0309/1/equidtypeofusage/FarmAnimal) | Farm animal | Equid that may be slaughtered for food production |

</div>

## Withers class

Classification of equids into two categories by their height at the
withers.

<div id="tbl-codelist-equidwithersclass">

Table 11: Values of the code list Withers class.

| Code | Name | Description |
|:---|:---|:---|
| [`GreaterThan148cm`](https://agriculture.ld.admin.ch/eCH-0309/1/equidwithersclass/GreaterThan148cm) | Withers height above 148 cm | Equids with a height at the withers of more than 148 cm |
| [`LessOrEqualThan148cm`](https://agriculture.ld.admin.ch/eCH-0309/1/equidwithersclass/LessOrEqualThan148cm) | Withers height up to 148 cm | Equids with a height at the withers of at most 148 cm |

</div>

# Safety considerations

Information about the explicitly relevant legal bases or a note that
during the implementation the rele-vant legal bases must be observed.

# Disclaimer

eCH-standards which the registered association eCH provides the user
free of charge or which make reference to eCH shall only have the status
of recommendations. The registered association eCH will not be liable in
any event for any decisions made or measures taken by the user based on
these documents. The user will be responsible for verifying the
documents himself prior to their use and to seek advice if required.
eCH-standards can and shall not replace the technical, organizational or
legal advice in the individual case.

Documents, procedures, methods, products and standards that are made
reference to in eCH-standards are possibly protected by trademarks,
copyrights or patents. It is the exclusive responsibil-ity of the user
to obtain the necessary licences from the entitled persons and/or
organizations.

Although the registered association eCH has taken adequate care to
prepare the eCH-standards with due diligence, it cannot grant any
warranty or guarantee that the information and documents provided are
up-to-date, complete, true or without any errors. eCH reserves the right
to change the contents of the eCH-standards at any time and without
prior announcement.

Any liability for damage caused by the use of the eCH-standards by the
user shall be excluded to the extent legally admissible.

# Copyrights

Persons preparing eCH-standards shall remain the owners of their
intellectual property rights. These persons, however, obligate
themselves to provide their intellectual property rights or other rights
in third party intellectual property rights, to the extent possible, to
the relevant technical units and the registered association eCH for free
and for unlimited use and further development as part of the purpose of
the association.

The standards prepared by the technical units can be used, distributed
and developed further for free and to an unlimited extent by stating the
name of the respective author of eCH.

eCH-standards are fully documented and free of any restrictions of
licence and/or patent law. The associated documentation can be requested
for free. These provisions shall apply to the standards prepared by eCH
only, however, not to any standards or products of third parties which
include reference to eCH-standards. The standards include the relevant
references to third party rights.

# Annex A - References

<div id="refs" class="references csl-bib-body">

<div id="ref-blw-agate" class="csl-entry">

<span class="csl-left-margin">\[Agate\]
</span><span class="csl-right-inline">Bundesamt für Landwirtschaft
(BLW): *agate.ch – der Online-Schalter für die Landwirtschaft*. URL
<https://www.blw.admin.ch/blw/de/home/politik/datenmanagement/agate.html>. -
retrieved 2026-10-30</span>

</div>

<div id="ref-blw-agrarumweltmonitoring" class="csl-entry">

<span class="csl-left-margin">\[Agrarumweltmonitoring\]
</span><span class="csl-right-inline">Bundesamt für Landwirtschaft
(BLW): *Agrarumweltmonitoring*. URL
<https://www.blw.admin.ch/de/agrarumweltmonitoring>. - retrieved
2026-10-30</span>

</div>

<div id="ref-sbv-agristat" class="csl-entry">

<span class="csl-left-margin">\[Agristat\]
</span><span class="csl-right-inline">Schweizer Bauernverband (SBV):
*Agristat – Statistik der Schweizer Landwirtschaft*. URL
<https://www.sbv-usp.ch/de/services/agristat-statistik-der-schweizer-landwirtschaft>. -
retrieved 2026-10-30</span>

</div>

<div id="ref-animaltracing-openapi" class="csl-entry">

<span class="csl-left-margin">\[AnimalTracing openAPI\]
</span><span class="csl-right-inline">Identitas AG: *TVD API Gateway
Animal Tracing*. URL
<https://test-01-tvd-api-at.identitas.ch/open-api/v1.0>. - retrieved
2026-11-04</span>

</div>

<div id="ref-bundesrat2015bse" class="csl-entry">

<span class="csl-left-margin">\[Bundesrat 2015\]
</span><span class="csl-right-inline">Der Bundesrat: *Erfolg nach 25
Jahren BSE-Bekämpfung*. URL <https://www.admin.ch/de/nsb?id=57438>. -
retrieved 2026-10-30</span>

</div>

<div id="ref-DZV" class="csl-entry">

<span class="csl-left-margin">\[DZV\]
</span><span class="csl-right-inline">[Verordnung vom 23. Oktober 2013
über die Direktzahlungen an die Landwirtschaft
(Direktzahlungsverordnung,
DZV)](https://www.fedlex.admin.ch/eli/cc/2013/765/de), 2013. — SR
910.13</span>

</div>

<div id="ref-eCH-0261:1.1.0" class="csl-entry">

<span class="csl-left-margin">\[eCH-0261 1.1.0\]
</span><span class="csl-right-inline"><span class="nocase">eCH-Fachgruppe
AgriFood</span>: *[eCH-0261 Datenstandard Agrardaten – Betriebs- und
Unternehmensstammdaten](https://www.ech.ch/de/ech/ech-0261/1.1.0)*
(eCH-Standard) : Verein eCH, 2026</span>

</div>

<div id="ref-eurlex-animal-health-law" class="csl-entry">

<span class="csl-left-margin">\[EUR-Lex\]
</span><span class="csl-right-inline">Amt für Veröffentlichungen der
Europäischen Union: *Das EU-Tiergesundheitsrecht*. URL
<https://eur-lex.europa.eu/DE/legal-content/summary/the-eu-animal-health-law.html>. -
retrieved 2026-10-30. — EUR-Lex – Zusammenfassungen der
EU-Gesetzgebung</span>

</div>

<div id="ref-IdTVD-V" class="csl-entry">

<span class="csl-left-margin">\[IdTVD-V\]
</span><span class="csl-right-inline">[Verordnung vom 3. November 2021
über die Identitas AG und die Tierverkehrsdatenbank
(IdTVD-V)](https://www.fedlex.admin.ch/eli/cc/2021/751/de), 2021. — SR
916.404.1</span>

</div>

<div id="ref-identitas-labelbase" class="csl-entry">

<span class="csl-left-margin">\[Labelbase\]
</span><span class="csl-right-inline">Identitas AG: *Labelbase*. URL
<https://www.identitas.ch/produkte/labelbase>. - retrieved
2026-10-30</span>

</div>

<div id="ref-LwG" class="csl-entry">

<span class="csl-left-margin">\[LwG\]
</span><span class="csl-right-inline">[Bundesgesetz vom 29. April 1998
über die Landwirtschaft (Landwirtschaftsgesetz,
LwG)](https://www.fedlex.admin.ch/eli/cc/1998/3033_3033_3033/de), 1998.
— SR 910.1</span>

</div>

<div id="ref-proviande-herkunft" class="csl-entry">

<span class="csl-left-margin">\[Proviande\]
</span><span class="csl-right-inline">Proviande: *Herkunft*. URL
<https://www.proviande.ch/de/herkunft>. - retrieved 2026-10-30</span>

</div>

<div id="ref-bfs-stru" class="csl-entry">

<span class="csl-left-margin">\[STRU\]
</span><span class="csl-right-inline">Bundesamt für Statistik (BFS):
*Landwirtschaftliche Strukturerhebung*. URL
<https://www.bfs.admin.ch/bfs/de/home/statistiken/land-forstwirtschaft/erhebungen/stru.html>. -
retrieved 2026-10-30</span>

</div>

<div id="ref-identitas-tierstatistik" class="csl-entry">

<span class="csl-left-margin">\[Tierstatistik\]
</span><span class="csl-right-inline">Identitas AG: *Tierstatistik*. URL
<https://tierstatistik.identitas.ch>. - retrieved 2026-10-30</span>

</div>

<div id="ref-TSG" class="csl-entry">

<span class="csl-left-margin">\[TSG\]
</span><span class="csl-right-inline">[Tierseuchengesetz vom 1. Juli
1966 (TSG)](https://www.fedlex.admin.ch/eli/cc/1966/1565_1621_1604/de),
1966. — SR 916.40</span>

</div>

<div id="ref-TSV" class="csl-entry">

<span class="csl-left-margin">\[TSV\]
</span><span class="csl-right-inline">[Tierseuchenverordnung vom 27.
Juni 1995
(TSV)](https://www.fedlex.admin.ch/eli/cc/1995/3716_3716_3716/de), 1995.
— SR 916.401</span>

</div>

<div id="ref-Turtle" class="csl-entry">

<span class="csl-left-margin">\[Turtle\]
</span><span class="csl-right-inline">Beckett, David ; Berners-Lee,
Tim ; Prud’hommeaux, Eric ; Carothers, Gavin: *[RDF 1.1 Turtle – Terse
RDF Triple Language](https://www.w3.org/TR/turtle/)* (W3C
Recommendation) : World Wide Web Consortium (W3C), 2014</span>

</div>

<div id="ref-TVD-Verordnung" class="csl-entry">

<span class="csl-left-margin">\[TVD-Verordnung\]
</span><span class="csl-right-inline">[Verordnung vom 26. Oktober 2011
über die Tierverkehrsdatenbank
(TVD-Verordnung)](https://www.fedlex.admin.ch/eli/cc/2011/775/de), 2011.
— SR 916.404.1</span>

</div>

</div>

# Annex B - Cooperation and Verification

<div id="tbl-authors">

Table 12: Authors and review

| Name                     | Organisation                              |
|:-------------------------|:------------------------------------------|
| Jaquelino Barbosa        | Qualitas AG                               |
| Florian Frauchiger       | Geschäftsstelle IKT VSKT                  |
| Daniela Hadorn Schneider | Federal Food Safety and Veterinary Office |
| David Joller             | Identitas AG                              |
| Christoph Keller         | VSKT                                      |
| Damian Oswald            | Federal Office for Agriculture            |
| Matthieu Perthuis        | GS1 Switzerland                           |
| Sara Schärrer            | Federal Food Safety and Veterinary Office |
| Domenic Schneider        | GS1 Switzerland                           |
| Heinzpeter Schwermer     | Federal Food Safety and Veterinary Office |
| Lea Stauber              | Federal Office for Agriculture            |
| Christian Wilda          | Federal Office for Agriculture            |

</div>

# Annex C - Abbreviations and Glossary

<div id="tbl-glossary">

Table 13: Glossary of eCH-0309

<table>
<colgroup>
<col style="width: 35%" />
<col style="width: 65%" />
</colgroup>
<thead>
<tr>
<th style="text-align: left;">Term</th>
<th style="text-align: left;">Description</th>
</tr>
</thead>
<tbody>
<tr>
<td style="text-align: left;"><strong>Agricultural policy information
system</strong> (AGIS)</td>
<td style="text-align: left;">Information system for farm, structural
and contribution data (<a
href="https://www.blw.admin.ch/de/anwendung-agis">FOAG</a>).</td>
</tr>
<tr>
<td style="text-align: left;"><strong>Agricultural Terminology
Ordinance</strong> (LBV)</td>
<td style="text-align: left;">Ordinance on agricultural terminology and
the recognition of farm types (<a
href="https://www.fedlex.admin.ch/eli/cc/1999/13/de">SR
910.91</a>).</td>
</tr>
<tr>
<td style="text-align: left;"><strong>Animal Diseases Ordinance</strong>
(TSV)</td>
<td style="text-align: left;"><a
href="https://www.fedlex.admin.ch/eli/cc/1995/3716_3716_3716/de">SR
916.401</a></td>
</tr>
<tr>
<td style="text-align: left;"><strong>Animal holding</strong></td>
<td style="text-align: left;">Animal holding within the meaning of TSV
Art. 6 let. o: agricultural animal holdings within the meaning of LBV
Art. 11, transhumant herds, livestock trading companies with stables and
facilities for keeping animals, veterinary clinics, slaughterhouses,
livestock markets, livestock auctions, livestock shows and similar
events, non-commercial animal holdings, aquaculture operations (IdTVD-V
Art. 2 let. b).</td>
</tr>
<tr>
<td style="text-align: left;"><strong>Animal movement database</strong>
(TVD)</td>
<td style="text-align: left;">The animal movement database (TVD) forms
the basis for the traceability of the animals registered in it (<a
href="https://www.identitas.ch/produkte/tvd">identitas.ch</a>).</td>
</tr>
<tr>
<td style="text-align: left;"><strong>Application programming
interface</strong> (API)</td>
<td style="text-align: left;">A technical interface through which
programs exchange data with another system, e.g. the TVD interface
AnimalTracing.</td>
</tr>
<tr>
<td style="text-align: left;"><strong>Bovine spongiform
encephalopathy</strong> (BSE)</td>
<td style="text-align: left;">Disease to be eradicated (TSV Art.
3).</td>
</tr>
<tr>
<td style="text-align: left;"><strong>Bovine viral diarrhoea</strong>
(BVD)</td>
<td style="text-align: left;">Disease to be eradicated (TSV Art. 3). The
TVD takes over the BVD status of animals and animal holdings from the
information system for enforcement data of the public veterinary service
(IdTVD-V Art. 12 let. b no. 1).</td>
</tr>
<tr>
<td style="text-align: left;"><strong>Business and Enterprise
Register</strong> (BUR)</td>
<td style="text-align: left;">The Business and Enterprise Register (BUR)
covers all enterprises and establishments active in Switzerland (<a
href="https://www.bfs.admin.ch/de/unternehmensregister-bur">bfs.admin.ch</a>).</td>
</tr>
<tr>
<td style="text-align: left;"><strong>Business identification
number</strong> (UID)</td>
<td style="text-align: left;">The business identification number (UID)
identifies every enterprise active in Switzerland (<a
href="https://www.bfs.admin.ch/de/unternehmensidentifikation-uid">bfs.admin.ch</a>).</td>
</tr>
<tr>
<td style="text-align: left;"><strong>Farm manager</strong></td>
<td style="text-align: left;">The natural or legal person or partnership
that runs a farm on its own account and at its own risk and thus bears
the business risk (LBV Art. 2 para. 1).</td>
</tr>
<tr>
<td style="text-align: left;"><strong>Federal building
identifier</strong> (EGID)</td>
<td style="text-align: left;"></td>
</tr>
<tr>
<td style="text-align: left;"><strong>Federal Office for
Agriculture</strong> (FOAG)</td>
<td style="text-align: left;"></td>
</tr>
<tr>
<td style="text-align: left;"><strong>Federal Statistical
Office</strong> (FSO)</td>
<td style="text-align: left;"></td>
</tr>
<tr>
<td style="text-align: left;"><strong>Home holding</strong></td>
<td style="text-align: left;">For cattle, a home holding can be recorded
in order to represent an animal’s affiliation to an animal holding while
the animal is located on another local unit.</td>
</tr>
<tr>
<td style="text-align: left;"><strong>Internationalized Resource
Identifier</strong> (IRI)</td>
<td style="text-align: left;">A Unicode string that conforms to the
syntax defined in RFC 3987 (<a
href="https://www.w3.org/TR/rdf11-concepts/">RDF 1.1 Concepts</a>).</td>
</tr>
<tr>
<td style="text-align: left;"><strong>Linked Data Service</strong>
(LINDAS)</td>
<td style="text-align: left;">Linked Data Services LINDAS allow public
administrations to publish their data in the form of Knowledge Graphs.
LINDAS is operated by the Swiss Federal Archives (<a
href="https://lindas.admin.ch/">lindas.admin.ch</a>).</td>
</tr>
<tr>
<td style="text-align: left;"><strong>Livestock unit</strong> (GVE)</td>
<td style="text-align: left;">Unit into which agricultural livestock of
the various categories is converted; the factors are set out in the
annex to the LBV (LBV Art. 27 para. 1). Figure 1 uses the German
abbreviation.</td>
</tr>
<tr>
<td style="text-align: left;"><strong>Lumpy skin disease</strong>
(LSD)</td>
<td style="text-align: left;">Highly contagious disease, listed in the
TSV as «Dermatitis nodularis (Lumpy skin disease)» (TSV Art. 2).</td>
</tr>
<tr>
<td style="text-align: left;"><strong>Ordinance on Animal
By-Products</strong> (VTNP)</td>
<td style="text-align: left;">Ordinance on Animal By-Products (<a
href="https://www.fedlex.admin.ch/eli/cc/2011/372/de">SR
916.441.22</a>). Figure 1 uses the German abbreviation.</td>
</tr>
<tr>
<td style="text-align: left;"><strong>Ordinance on Identitas AG and the
animal movement database</strong> (IdTVD-V)</td>
<td style="text-align: left;"><a
href="https://www.fedlex.admin.ch/eli/cc/2021/751/de">SR
916.404.1</a></td>
</tr>
<tr>
<td style="text-align: left;"><strong>Reporting person</strong></td>
<td style="text-align: left;">The person or persons who make
notifications for an animal holding or for an equid owner.</td>
</tr>
<tr>
<td style="text-align: left;"><strong>Resource Description
Framework</strong> (RDF)</td>
<td style="text-align: left;">A framework for representing information
in the Web (<a href="https://www.w3.org/TR/rdf11-concepts/">RDF 1.1
Concepts</a>).</td>
</tr>
<tr>
<td style="text-align: left;"><strong>Triple</strong></td>
<td style="text-align: left;"><p>An RDF triple consists of three
components: the subject, the predicate and the object (<a
href="https://www.w3.org/TR/rdf11-concepts/">RDF 1.1 Concepts</a>).</p>
<p><em>Broader</em>: Resource Description Framework</p></td>
</tr>
<tr>
<td style="text-align: left;"><strong>Unified Modeling Language</strong>
(UML)</td>
<td style="text-align: left;">A standardised graphical language for
representing data models and software, e.g. in class diagrams.</td>
</tr>
<tr>
<td style="text-align: left;"><strong>Universal Equine Life
Number</strong> (UELN)</td>
<td style="text-align: left;">Identification number of an equid (IdTVD-V
Art. 2 let. c no. 2).</td>
</tr>
</tbody>
</table>

</div>

# Annex D - Mapping to the TVD interface

<a href="#tbl-animaltracing-attributes" class="quarto-xref">Table 14</a>
shows, for each class and attribute of the data model, the corresponding
field of the openAPI interface AnimalTracing \[AnimalTracing openAPI\].
For a class, the schema of the interface is given; for an attribute, the
field in the form `Schema.field`. Where an attribute shows only the name
of an enum, such as `EnumGenus`, its values come from that enum. Where
the fields differ by livestock species, all of them are listed. A dash
means that the openAPI interface contains no corresponding field. This
applies to the group notifications for pigs and poultry and to the
notifications on equids. These are described only in the AnimalTracing
web service (technical service description v1.32.1).

<div id="tbl-animaltracing-attributes">

Table 14: Fields of the TVD interface that the classes and attributes of
the data model correspond to.

<table>
<colgroup>
<col style="width: 20%" />
<col style="width: 30%" />
<col style="width: 50%" />
</colgroup>
<thead>
<tr>
<th style="text-align: left;">Class</th>
<th style="text-align: left;">Attribute</th>
<th style="text-align: left;">Field of the TVD interface</th>
</tr>
</thead>
<tbody>
<tr>
<td style="text-align: left;"><a href="#sec-nodeshape-legalunit">Legal
unit</a></td>
<td style="text-align: left;">(class)</td>
<td
style="text-align: left;"><code>LegalUnitOrganisationResponse</code><br />
<code>LegalUnitPersonResponse</code></td>
</tr>
<tr>
<td style="text-align: left;"><a
href="#sec-nodeshape-animalkeeper">Animal keeper</a></td>
<td style="text-align: left;">(class)</td>
<td style="text-align: left;"><code>FarmManagerV1Response</code><br />
<code>LegalUnitOrganisationResponse</code><br />
<code>LegalUnitPersonResponse</code></td>
</tr>
<tr>
<td style="text-align: left;"><a href="#sec-nodeshape-localunit">Local
unit</a></td>
<td style="text-align: left;">(class)</td>
<td style="text-align: left;"><code>FarmDataV1Response</code><br />
<code>LocalUnitOwnResponse</code><br />
<code>LocalUnitPublicResponse</code></td>
</tr>
<tr>
<td style="text-align: left;"></td>
<td style="text-align: left;">Animal keeper (<a
href="https://agriculture.ld.admin.ch/eCH-0309/1/animalKeeper">:animalKeeper</a>)</td>
<td
style="text-align: left;"><code>LocalUnitOwnResponse.mainUid</code></td>
</tr>
<tr>
<td style="text-align: left;"></td>
<td style="text-align: left;">TVD number (<a
href="https://agriculture.ld.admin.ch/eCH-0309/1/tvdNumber">:tvdNumber</a>)</td>
<td
style="text-align: left;"><code>FarmDataV1Response.atdNumber</code><br />
<code>LocalUnitOwnResponse.atdNumber</code></td>
</tr>
<tr>
<td style="text-align: left;"></td>
<td style="text-align: left;">Farm type (<a
href="https://agriculture.ld.admin.ch/eCH-0309/1/farmType">:farmType</a>)</td>
<td
style="text-align: left;"><code>FarmDataV1Response.farmType</code><br />
<code>LocalUnitResponse.farmType</code></td>
</tr>
<tr>
<td style="text-align: left;"></td>
<td style="text-align: left;">BVD status (<a
href="https://agriculture.ld.admin.ch/eCH-0309/1/bvdState">:bvdState</a>)</td>
<td style="text-align: left;"><code>BvdState</code></td>
</tr>
<tr>
<td style="text-align: left;"></td>
<td style="text-align: left;">Footrot status (<a
href="https://agriculture.ld.admin.ch/eCH-0309/1/footRotState">:footRotState</a>)</td>
<td style="text-align: left;"><code>FootRotState</code></td>
</tr>
<tr>
<td style="text-align: left;"><a href="#sec-nodeshape-animal">Individual
animal</a></td>
<td style="text-align: left;">(class)</td>
<td style="text-align: left;"><code>CattleDetailV1Response</code><br />
<code>EquidDetailsV1EquidResponse</code><br />
<code>GoatDetailV1Response</code><br />
<code>SheepDetailV1Response</code></td>
</tr>
<tr>
<td style="text-align: left;"></td>
<td style="text-align: left;">Mother (<a
href="https://agriculture.ld.admin.ch/eCH-0309/1/mother">:mother</a>)</td>
<td
style="text-align: left;"><code>CattleDetailV1ParentageResponse.motherEartagNumber</code><br />
<code>EquidDetailsParentageResponse.motherUeln</code><br />
<code>GoatDetailV1ParentageResponse.motherEartagNumber</code><br />
<code>SheepDetailV1ParentageResponse.motherEartagNumber</code></td>
</tr>
<tr>
<td style="text-align: left;"></td>
<td style="text-align: left;">Current location (<a
href="https://agriculture.ld.admin.ch/eCH-0309/1/currentLocalUnit">:currentLocalUnit</a>)</td>
<td
style="text-align: left;"><code>CattleDetailV1LocationResponse.currentLocalUnitLocalId</code><br />
<code>EquidOwnershipListV1EquidResponse.currentFarm</code><br />
<code>GoatDetailV1LocationResponse.currentLocalUnitLocalId</code><br />
<code>SheepDetailV1LocationResponse.currentLocalUnitLocalId</code></td>
</tr>
<tr>
<td style="text-align: left;"></td>
<td style="text-align: left;">Identifier (<a
href="https://agriculture.ld.admin.ch/eCH-0309/1/identifier">:identifier</a>)</td>
<td
style="text-align: left;"><code>CattleDetailV1Response.eartagNumber</code><br />
<code>EquidDetailsV1EquidResponse.ueln</code><br />
<code>GoatDetailV1Response.eartagNumber</code><br />
<code>SheepDetailV1Response.eartagNumber</code></td>
</tr>
<tr>
<td style="text-align: left;"></td>
<td style="text-align: left;">Genus (<a
href="https://agriculture.ld.admin.ch/eCH-0309/1/genus">:genus</a>)</td>
<td style="text-align: left;"><code>EnumGenus</code></td>
</tr>
<tr>
<td style="text-align: left;"></td>
<td style="text-align: left;">Gender (<a
href="https://agriculture.ld.admin.ch/eCH-0309/1/gender">:gender</a>)</td>
<td style="text-align: left;"><code>EnumGender</code></td>
</tr>
<tr>
<td style="text-align: left;"></td>
<td style="text-align: left;">Date of birth (<a
href="https://agriculture.ld.admin.ch/eCH-0309/1/dateOfBirth">:dateOfBirth</a>)</td>
<td
style="text-align: left;"><code>CattleDetailV1Response.dateOfBirth</code><br />
<code>EquidDetailsV1EquidResponse.dateOfBirth</code><br />
<code>GoatDetailV1Response.dateOfBirth</code><br />
<code>SheepDetailV1Response.dateOfBirth</code></td>
</tr>
<tr>
<td style="text-align: left;"></td>
<td style="text-align: left;">Date of death (<a
href="https://agriculture.ld.admin.ch/eCH-0309/1/dateOfDeath">:dateOfDeath</a>)</td>
<td
style="text-align: left;"><code>CattleDetailV1Response.dateOfDeath</code><br />
<code>EquidDetailsV1EquidResponse.dateOfDeath</code><br />
<code>GoatDetailV1Response.dateOfDeath</code><br />
<code>SheepDetailV1Response.dateOfDeath</code></td>
</tr>
<tr>
<td style="text-align: left;"></td>
<td style="text-align: left;">Castrated (<a
href="https://agriculture.ld.admin.ch/eCH-0309/1/castrated">:castrated</a>)</td>
<td
style="text-align: left;"><code>CattleDetailV1Response.isCastrated</code><br />
<code>EquidDetailsV1EquidResponse.isCastrated</code></td>
</tr>
<tr>
<td style="text-align: left;"></td>
<td style="text-align: left;">Name (<a
href="https://agriculture.ld.admin.ch/eCH-0309/1/name">:name</a>)</td>
<td
style="text-align: left;"><code>CattleDetailV1Response.name</code><br />
<code>EquidDetailsV1EquidResponse.name</code><br />
<code>GoatDetailV1Response.name</code><br />
<code>SheepDetailV1Response.name</code></td>
</tr>
<tr>
<td style="text-align: left;"></td>
<td style="text-align: left;">Breed (<a
href="https://agriculture.ld.admin.ch/eCH-0309/1/breed">:breed</a>)</td>
<td
style="text-align: left;"><code>CattleDetailV1Response.breed</code><br />
<code>EquidDetailsV1EquidResponse.breed</code><br />
<code>GoatDetailV1Response.breed</code><br />
<code>SheepDetailV1Response.breed</code></td>
</tr>
<tr>
<td style="text-align: left;"><a
href="#sec-nodeshape-ruminant">Ruminant</a></td>
<td style="text-align: left;">(class)</td>
<td style="text-align: left;"><code>CattleDetailV1Response</code><br />
<code>GoatDetailV1Response</code><br />
<code>SheepDetailV1Response</code></td>
</tr>
<tr>
<td style="text-align: left;"></td>
<td style="text-align: left;">Father (<a
href="https://agriculture.ld.admin.ch/eCH-0309/1/father">:father</a>)</td>
<td
style="text-align: left;"><code>CattleDetailV1ParentageResponse.fatherEartagNumber</code><br />
<code>GoatDetailV1ParentageResponse.fatherEartagNumber</code><br />
<code>SheepDetailV1ParentageResponse.fatherEartagNumber</code></td>
</tr>
<tr>
<td style="text-align: left;"></td>
<td style="text-align: left;">Genus (<a
href="https://agriculture.ld.admin.ch/eCH-0309/1/genus">:genus</a>)</td>
<td style="text-align: left;"><code>EnumGenus</code></td>
</tr>
<tr>
<td style="text-align: left;"></td>
<td style="text-align: left;">Animal history state (<a
href="https://agriculture.ld.admin.ch/eCH-0309/1/historyState">:historyState</a>)</td>
<td style="text-align: left;"><code>EnumAnimalHistoryState</code></td>
</tr>
<tr>
<td style="text-align: left;"></td>
<td style="text-align: left;">Type of use (<a
href="https://agriculture.ld.admin.ch/eCH-0309/1/typeOfUse">:typeOfUse</a>)</td>
<td style="text-align: left;"><code>EnumAnimalTypeOfUse</code></td>
</tr>
<tr>
<td style="text-align: left;"></td>
<td style="text-align: left;">LSD vaccination status (<a
href="https://agriculture.ld.admin.ch/eCH-0309/1/lsdVaccinationState">:lsdVaccinationState</a>)</td>
<td style="text-align: left;"><code>EnumCattleLsdState</code></td>
</tr>
<tr>
<td style="text-align: left;"></td>
<td style="text-align: left;">LSD vaccination date (<a
href="https://agriculture.ld.admin.ch/eCH-0309/1/lsdVaccinationDate">:lsdVaccinationDate</a>)</td>
<td
style="text-align: left;"><code>CattleDetailV1DiseasesResponse.lsdVaccinationDate</code></td>
</tr>
<tr>
<td style="text-align: left;"><a
href="#sec-nodeshape-equid">Equid</a></td>
<td style="text-align: left;">(class)</td>
<td
style="text-align: left;"><code>EquidDetailsEquidResponse</code><br />
<code>EquidDetailsPublicEquidResponse</code></td>
</tr>
<tr>
<td style="text-align: left;"></td>
<td style="text-align: left;">Owner (<a
href="https://agriculture.ld.admin.ch/eCH-0309/1/owner">:owner</a>)</td>
<td
style="text-align: left;"><code>EquidDetailsOwnerResponse.uid</code><br />
<code>EquidOwnershipListV1LegalUnitResponse.uid</code></td>
</tr>
<tr>
<td style="text-align: left;"></td>
<td style="text-align: left;">Genetic mother (<a
href="https://agriculture.ld.admin.ch/eCH-0309/1/geneticMother">:geneticMother</a>)</td>
<td
style="text-align: left;"><code>EquidDetailsParentageResponse.geneticMotherUeln</code></td>
</tr>
<tr>
<td style="text-align: left;"></td>
<td style="text-align: left;">Genus (<a
href="https://agriculture.ld.admin.ch/eCH-0309/1/genus">:genus</a>)</td>
<td style="text-align: left;"><code>EnumGenus</code></td>
</tr>
<tr>
<td style="text-align: left;"></td>
<td style="text-align: left;">Withers class (<a
href="https://agriculture.ld.admin.ch/eCH-0309/1/withersClass">:withersClass</a>)</td>
<td style="text-align: left;"><code>EnumEquidWithersClass</code></td>
</tr>
<tr>
<td style="text-align: left;"></td>
<td style="text-align: left;">Notification state (<a
href="https://agriculture.ld.admin.ch/eCH-0309/1/notificationState">:notificationState</a>)</td>
<td
style="text-align: left;"><code>EnumEquidNotificationState</code></td>
</tr>
<tr>
<td style="text-align: left;"></td>
<td style="text-align: left;">Type of use (<a
href="https://agriculture.ld.admin.ch/eCH-0309/1/typeOfEquidUsage">:typeOfEquidUsage</a>)</td>
<td style="text-align: left;"><code>EquidTypeOfUsage</code></td>
</tr>
<tr>
<td style="text-align: left;"></td>
<td style="text-align: left;">Equid species (<a
href="https://agriculture.ld.admin.ch/eCH-0309/1/species">:species</a>)</td>
<td style="text-align: left;"><code>EquidSpecies</code></td>
</tr>
<tr>
<td style="text-align: left;"></td>
<td style="text-align: left;">Microchip number (<a
href="https://agriculture.ld.admin.ch/eCH-0309/1/microchipNumber">:microchipNumber</a>)</td>
<td
style="text-align: left;"><code>EquidDetailsV1EquidResponse.microchipNumber</code></td>
</tr>
<tr>
<td style="text-align: left;"></td>
<td style="text-align: left;">Place of birth (<a
href="https://agriculture.ld.admin.ch/eCH-0309/1/placeOfBirth">:placeOfBirth</a>)</td>
<td
style="text-align: left;"><code>EquidDetailsV1EquidResponse.placeOfBirth</code></td>
</tr>
<tr>
<td style="text-align: left;"><a
href="#sec-nodeshape-animalnotification">Individual animal
notification</a></td>
<td style="text-align: left;">(class)</td>
<td
style="text-align: left;"><code>CattleDetailV1NotificationResponse</code><br />
<code>GoatDetailV1NotificationResponse</code><br />
<code>SheepDetailV1NotificationResponse</code></td>
</tr>
<tr>
<td style="text-align: left;"></td>
<td style="text-align: left;">Individual animal (<a
href="https://agriculture.ld.admin.ch/eCH-0309/1/animal">:animal</a>)</td>
<td
style="text-align: left;"><code>CattleDetailV1Response.eartagNumber</code><br />
<code>GoatDetailV1Response.eartagNumber</code><br />
<code>SheepDetailV1Response.eartagNumber</code></td>
</tr>
<tr>
<td style="text-align: left;"></td>
<td style="text-align: left;">Local unit (<a
href="https://agriculture.ld.admin.ch/eCH-0309/1/localUnit">:localUnit</a>)</td>
<td
style="text-align: left;"><code>CattleDetailV1NotificationResponse.localId</code><br />
<code>GoatDetailV1NotificationResponse.localId</code><br />
<code>SheepDetailV1NotificationResponse.localId</code></td>
</tr>
<tr>
<td style="text-align: left;"></td>
<td style="text-align: left;">Origin (<a
href="https://agriculture.ld.admin.ch/eCH-0309/1/originLocalUnit">:originLocalUnit</a>)</td>
<td
style="text-align: left;"><code>ArrivalNotificationResponse.originLocalId</code></td>
</tr>
<tr>
<td style="text-align: left;"></td>
<td style="text-align: left;">ID (<a
href="https://agriculture.ld.admin.ch/eCH-0309/1/id">:id</a>)</td>
<td
style="text-align: left;"><code>CattleDetailV1NotificationResponse.id</code><br />
<code>GoatDetailV1NotificationResponse.id</code><br />
<code>SheepDetailV1NotificationResponse.id</code></td>
</tr>
<tr>
<td style="text-align: left;"></td>
<td style="text-align: left;">Owner (<a
href="https://agriculture.ld.admin.ch/eCH-0309/1/owner">:owner</a>)</td>
<td style="text-align: left;">–</td>
</tr>
<tr>
<td style="text-align: left;"></td>
<td style="text-align: left;">Genus (<a
href="https://agriculture.ld.admin.ch/eCH-0309/1/genus">:genus</a>)</td>
<td style="text-align: left;"><code>EnumGenus</code></td>
</tr>
<tr>
<td style="text-align: left;"></td>
<td style="text-align: left;">Notification type (<a
href="https://agriculture.ld.admin.ch/eCH-0309/1/notificationType">:notificationType</a>)</td>
<td
style="text-align: left;"><code>CattleDetailV1NotificationResponse.notificationType</code><br />
<code>GoatDetailV1NotificationResponse.notificationType</code><br />
<code>SheepDetailV1NotificationResponse.notificationType</code></td>
</tr>
<tr>
<td style="text-align: left;"></td>
<td style="text-align: left;">Event date (<a
href="https://agriculture.ld.admin.ch/eCH-0309/1/eventDate">:eventDate</a>)</td>
<td
style="text-align: left;"><code>CattleDetailV1NotificationResponse.eventDate</code><br />
<code>GoatDetailV1NotificationResponse.eventDate</code><br />
<code>SheepDetailV1NotificationResponse.eventDate</code></td>
</tr>
<tr>
<td style="text-align: left;"></td>
<td style="text-align: left;">Notification date (<a
href="https://agriculture.ld.admin.ch/eCH-0309/1/notificationDate">:notificationDate</a>)</td>
<td
style="text-align: left;"><code>CattleDetailV1NotificationResponse.notificationDateTime</code><br />
<code>GoatDetailV1NotificationResponse.notificationDateTime</code><br />
<code>SheepDetailV1NotificationResponse.notificationDateTime</code></td>
</tr>
<tr>
<td style="text-align: left;"><a
href="#sec-nodeshape-groupnotification">Group notification</a></td>
<td style="text-align: left;">(class)</td>
<td style="text-align: left;">–</td>
</tr>
<tr>
<td style="text-align: left;"><a
href="#sec-nodeshape-stay">Stay</a></td>
<td style="text-align: left;">(class)</td>
<td
style="text-align: left;"><code>CattleDetailV1StaysResponse</code><br />
<code>EquidDetailsV1FarmHistoryResponse</code><br />
<code>GoatDetailV1StaysResponse</code><br />
<code>SheepDetailV1StaysResponse</code></td>
</tr>
<tr>
<td style="text-align: left;"></td>
<td style="text-align: left;">Individual animal (<a
href="https://agriculture.ld.admin.ch/eCH-0309/1/animal">:animal</a>)</td>
<td
style="text-align: left;"><code>CattleDetailV1Response.eartagNumber</code><br />
<code>EquidDetailsV1EquidResponse.ueln</code><br />
<code>GoatDetailV1Response.eartagNumber</code><br />
<code>SheepDetailV1Response.eartagNumber</code></td>
</tr>
<tr>
<td style="text-align: left;"></td>
<td style="text-align: left;">Local unit (<a
href="https://agriculture.ld.admin.ch/eCH-0309/1/localUnit">:localUnit</a>)</td>
<td
style="text-align: left;"><code>CattleDetailV1StaysResponse.stayLocalUnit</code><br />
<code>EquidDetailsV1FarmHistoryResponse.localId</code><br />
<code>GoatDetailV1StaysResponse.stayLocalUnit</code><br />
<code>SheepDetailV1StaysResponse.stayLocalUnit</code></td>
</tr>
<tr>
<td style="text-align: left;"></td>
<td style="text-align: left;">Date of arrival (<a
href="https://agriculture.ld.admin.ch/eCH-0309/1/dateOfArrival">:dateOfArrival</a>)</td>
<td
style="text-align: left;"><code>CattleDetailV1StaysResponse.arrival</code><br />
<code>EquidDetailsV1FarmHistoryResponse.dateOfArrival</code><br />
<code>GoatDetailV1StaysResponse.arrival</code><br />
<code>SheepDetailV1StaysResponse.arrival</code></td>
</tr>
<tr>
<td style="text-align: left;"></td>
<td style="text-align: left;">Date of departure (<a
href="https://agriculture.ld.admin.ch/eCH-0309/1/dateOfLeaving">:dateOfLeaving</a>)</td>
<td
style="text-align: left;"><code>CattleDetailV1StaysResponse.leaving</code><br />
<code>EquidDetailsV1FarmHistoryResponse.dateOfLeaving</code><br />
<code>GoatDetailV1StaysResponse.leaving</code><br />
<code>SheepDetailV1StaysResponse.leaving</code></td>
</tr>
<tr>
<td style="text-align: left;"></td>
<td style="text-align: left;">Abroad (<a
href="https://agriculture.ld.admin.ch/eCH-0309/1/abroad">:abroad</a>)</td>
<td
style="text-align: left;"><code>EquidDetailsV1FarmHistoryResponse.isAbroad</code></td>
</tr>
</tbody>
</table>

</div>

For the code lists in
<a href="#tbl-animaltracing-enums" class="quarto-xref">Table 15</a>, the
code of a value is the member of the same name of an enum of the TVD
interface AnimalTracing.

For notification type, the interface holds the notification types per
livestock species in enums of their own, partly under other names. The
following table shows which members of the interface correspond to a
value; values without a corresponding value in the interface are not
listed.

<div id="tbl-animaltracing-enums">

Table 15: Enums of the TVD interface from which the code lists take
their codes.

| Code list | Enum of the interface |
|:---|:---|
| [Animal history state](#sec-codelist-animalhistorystate) | `EnumAnimalHistoryState` |
| [Equid notification state](#sec-codelist-equidnotificationstate) | `EnumEquidNotificationState` |
| [Equid species](#sec-codelist-equidspecies) | `EquidSpecies` |
| [Gender](#sec-codelist-gender) | `EnumGender` |
| [Genus](#sec-codelist-genus) | `EnumGenus` |
| [Type of use (cattle, sheep, goats)](#sec-codelist-animaltypeofuse) | `EnumAnimalTypeOfUse` |
| [Type of use (equids)](#sec-codelist-equidtypeofusage) | `EquidTypeOfUsage` |
| [Withers class](#sec-codelist-equidwithersclass) | `EnumEquidWithersClass` |

</div>

<div id="tbl-animaltracing-codelist-notificationtype">

Table 16: Corresponding values of the code list Notification type in the
TVD interface.

<table>
<colgroup>
<col style="width: 22%" />
<col style="width: 33%" />
<col style="width: 45%" />
</colgroup>
<thead>
<tr>
<th style="text-align: left;">Code</th>
<th style="text-align: left;">Name</th>
<th style="text-align: left;">TVD interface</th>
</tr>
</thead>
<tbody>
<tr>
<td style="text-align: left;"><a
href="https://agriculture.ld.admin.ch/eCH-0309/1/notificationtype/Arrival"><code>Arrival</code></a></td>
<td style="text-align: left;">Arrival</td>
<td
style="text-align: left;"><code>EnumCattleNotificationType.Arrival</code><br />
<code>EnumGoatNotificationType.Arrival</code><br />
<code>EnumSheepNotificationType.Arrival</code></td>
</tr>
<tr>
<td style="text-align: left;"><a
href="https://agriculture.ld.admin.ch/eCH-0309/1/notificationtype/Birth"><code>Birth</code></a></td>
<td style="text-align: left;">Birth</td>
<td
style="text-align: left;"><code>EnumCattleNotificationType.Birth</code><br />
<code>EnumGoatNotificationType.Birth</code><br />
<code>EnumSheepNotificationType.Birth</code></td>
</tr>
<tr>
<td style="text-align: left;"><a
href="https://agriculture.ld.admin.ch/eCH-0309/1/notificationtype/DeathBirth"><code>DeathBirth</code></a></td>
<td style="text-align: left;">Stillbirth</td>
<td
style="text-align: left;"><code>EnumCattleNotificationType.DeathBirth</code><br />
<code>EnumGoatNotificationType.DeathBirth</code><br />
<code>EnumSheepNotificationType.DeathBirth</code></td>
</tr>
<tr>
<td style="text-align: left;"><a
href="https://agriculture.ld.admin.ch/eCH-0309/1/notificationtype/Deceased"><code>Deceased</code></a></td>
<td style="text-align: left;">Death</td>
<td
style="text-align: left;"><code>EnumCattleNotificationType.Deceased</code><br />
<code>EnumGoatNotificationType.Deceased</code><br />
<code>EnumSheepNotificationType.Deceased</code></td>
</tr>
<tr>
<td style="text-align: left;"><a
href="https://agriculture.ld.admin.ch/eCH-0309/1/notificationtype/Export"><code>Export</code></a></td>
<td style="text-align: left;">Export</td>
<td
style="text-align: left;"><code>EnumCattleNotificationType.Export</code><br />
<code>EnumGoatNotificationType.Export</code><br />
<code>EnumSheepNotificationType.Export</code></td>
</tr>
<tr>
<td style="text-align: left;"><a
href="https://agriculture.ld.admin.ch/eCH-0309/1/notificationtype/FirstRegistration"><code>FirstRegistration</code></a></td>
<td style="text-align: left;">First registration</td>
<td
style="text-align: left;"><code>EnumGoatNotificationType.FirstRegistration</code><br />
<code>EnumSheepNotificationType.FirstRegistration</code></td>
</tr>
<tr>
<td style="text-align: left;"><a
href="https://agriculture.ld.admin.ch/eCH-0309/1/notificationtype/Import"><code>Import</code></a></td>
<td style="text-align: left;">Import</td>
<td
style="text-align: left;"><code>EnumCattleNotificationType.Import</code><br />
<code>EnumGoatNotificationType.Import</code><br />
<code>EnumSheepNotificationType.Import</code></td>
</tr>
<tr>
<td style="text-align: left;"><a
href="https://agriculture.ld.admin.ch/eCH-0309/1/notificationtype/Leaving"><code>Leaving</code></a></td>
<td style="text-align: left;">Departure</td>
<td
style="text-align: left;"><code>EnumCattleNotificationType.Leaving</code><br />
<code>EnumGoatNotificationType.Leaving</code><br />
<code>EnumSheepNotificationType.Leaving</code></td>
</tr>
<tr>
<td style="text-align: left;"><a
href="https://agriculture.ld.admin.ch/eCH-0309/1/notificationtype/OnFarmSlaughter"><code>OnFarmSlaughter</code></a></td>
<td style="text-align: left;">On-farm slaughter</td>
<td
style="text-align: left;"><code>EnumCattleNotificationType.YardSlaughter</code><br />
<code>EnumGoatNotificationType.OnFarmSlaughter</code><br />
<code>EnumSheepNotificationType.OnFarmSlaughter</code></td>
</tr>
<tr>
<td style="text-align: left;"><a
href="https://agriculture.ld.admin.ch/eCH-0309/1/notificationtype/Slaughter"><code>Slaughter</code></a></td>
<td style="text-align: left;">Slaughter</td>
<td
style="text-align: left;"><code>EnumCattleNotificationType.Slaughtering</code><br />
<code>EnumGoatNotificationType.Slaughter</code><br />
<code>EnumSheepNotificationType.Slaughter</code></td>
</tr>
</tbody>
</table>

</div>

# Annex E - Changes in comparison to previous version

Version 1.0.0 is the first version of this document. There is therefore
no previous version and no changes to report. Future changes per version
will be recorded in the [releases on
GitHub](https://github.com/blw-ofag-ufag/eCH-0309/releases).

# Annex F - Table of figures

# Annex G - Table of tables
