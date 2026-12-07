# Tierverkehrsdaten

7. Dezember 2026

- [Hinweis](#sec-note)
- [<span class="toc-section-number">1</span>
  Einleitung](#sec-introduction)
  - [<span class="toc-section-number">1.1</span> Status](#sec-status)
  - [<span class="toc-section-number">1.2</span>
    Anwendungsgebiet](#sec-scope-of-application)
  - [<span class="toc-section-number">1.3</span> Das Tiermeldewesen in
    der Schweiz](#sec-animal-movement-reporting)
  - [<span class="toc-section-number">1.4</span>
    Verweise](#sec-references)
- [<span class="toc-section-number">2</span> Kurznamen und
  Namespaces](#sec-namespaces)
- [<span class="toc-section-number">3</span>
  Datenmodell](#sec-data-model)
  - [<span class="toc-section-number">3.1</span> Rechtliche
    Einheit](#sec-nodeshape-legalunit)
  - [<span class="toc-section-number">3.2</span>
    Tierhaltender](#sec-nodeshape-animalkeeper)
  - [<span class="toc-section-number">3.3</span> Örtliche
    Einheit](#sec-nodeshape-localunit)
  - [<span class="toc-section-number">3.4</span>
    Einzeltier](#sec-nodeshape-animal)
  - [<span class="toc-section-number">3.5</span>
    Wiederkäuer](#sec-nodeshape-ruminant)
  - [<span class="toc-section-number">3.6</span>
    Equide](#sec-nodeshape-equid)
  - [<span class="toc-section-number">3.7</span> Meldung
    Einzeltier](#sec-nodeshape-animalnotification)
  - [<span class="toc-section-number">3.8</span>
    Gruppenmeldung](#sec-nodeshape-groupnotification)
  - [<span class="toc-section-number">3.9</span>
    Aufenthalt](#sec-nodeshape-stay)
- [<span class="toc-section-number">4</span>
  Wertebereiche](#sec-code-lists)
  - [<span class="toc-section-number">4.1</span>
    Betriebsform](#sec-codelist-farmtype)
  - [<span class="toc-section-number">4.2</span>
    Bewegungstyp](#sec-codelist-notificationtype)
  - [<span class="toc-section-number">4.3</span>
    Equidenart](#sec-codelist-equidspecies)
  - [<span class="toc-section-number">4.4</span>
    Geschlecht](#sec-codelist-gender)
  - [<span class="toc-section-number">4.5</span>
    Grössenkategorie](#sec-codelist-equidwithersclass)
  - [<span class="toc-section-number">4.6</span> Meldestatus
    Equide](#sec-codelist-equidnotificationstate)
  - [<span class="toc-section-number">4.7</span>
    Nutztierart](#sec-codelist-genus)
  - [<span class="toc-section-number">4.8</span>
    Tiergeschichtestatus](#sec-codelist-animalhistorystate)
  - [<span class="toc-section-number">4.9</span> Zweck
    (Equiden)](#sec-codelist-equidtypeofusage)
  - [<span class="toc-section-number">4.10</span> Zweck (Rinder, Schafe,
    Ziegen)](#sec-codelist-animaltypeofuse)
- [<span class="toc-section-number">5</span>
  Sicherheitsaspekte](#sec-safety-consideration)
- [<span class="toc-section-number">6</span>
  Haftungsausschluss](#sec-disclaimer)
- [<span class="toc-section-number">7</span>
  Urheberrechte](#sec-copyrights)
- [<span class="toc-section-number">8</span> Anhang A -
  Referenzen](#sec-appendix-a)
- [<span class="toc-section-number">9</span> Anhang B - Mitwirkung und
  Prüfung](#sec-appendix-b)
- [<span class="toc-section-number">10</span> Anhang C - Abkürzungen und
  Glossar](#sec-appendix-c)
- [<span class="toc-section-number">11</span> Anhang D - Abbildung auf
  die TVD-Schnittstelle](#sec-appendix-d)
- [<span class="toc-section-number">12</span> Anhang E - Änderungen
  gegenüber der Vorversion](#sec-appendix-e)
- [<span class="toc-section-number">13</span> Anhang F -
  Abbildungsverzeichnis](#sec-appendix-f)
- [<span class="toc-section-number">14</span> Anhang G -
  Tabellenverzeichnis](#sec-appendix-g)

# Hinweis

Im vorliegenden Dokument wird bei der Bezeichnung von Personen eine
geschlechtsneutrale Formulierung verwendet. Basis bildet der Leitfaden
der Bundeskanzlei. Je nach Situation kommen Paarformen (Bürgerinnen und
Bürger), geschlechtsabstrakte Formen (versicherte Person),
geschlechtsneutrale Formen (Versicherte) oder Umschreibungen ohne
Personenbezug zum Einsatz. Das generische Maskulin (Bürger) ist nicht
zulässig. Vollformen werden in fortlaufenden Texten verwendet, also in
Texten, die aus ausformulierten Sätzen bestehen. In verknappten
Textpassagen, namentlich in Tabellen, können Kurzformen verwendet
werden. Dabei wird die Kurzform mit Schrägstrich, aber ohne
Auslassungsstrich verwendet (Referent/in). Genderstern und ähnliche
Schreibweisen werden nicht verwendet.

# Einleitung

## Status

In Arbeit: Der Gebrauch ist nur innerhalb der Fachgruppe, bzw. im
Expertenausschuss zugelassen.

## Anwendungsgebiet

Das vorliegende Dokument beschreibt die Daten der Tierverkehrsdatenbank
(TVD) semantisch, um auch Fachpersonen ohne vertiefte IT-Kenntnisse ein
besseres Verständnis der Daten zu ermöglichen.

## Das Tiermeldewesen in der Schweiz

Die Land- und Ernährungswirtschaft in der Schweiz wurde in den 1990er
Jahren stark durch die Tierseuche «BSE» herausgefordert. Als sich 1996
die Erkenntnis der Übertragbarkeit der Krankheit vom Tier auf den
Menschen erhärtete, führte dies zu grosser Verunsicherung. In der Folge
stiegen die Erwartungen an die Sicherheit von tierischen Lebensmitteln
und das Bewusstsein für die Bedeutung der Lebensmittelkontrolle. Der
Ansatz «vom Stall bis auf den Teller» etablierte sich. Die
risikobasierte Überwachung, die lückenlose Rückverfolgbarkeit der
Nutztiere, die Kontrolle des Tierverkehrs, die Pflicht zur
Herkunftsdeklaration sowie Qualitätskontrollen in der gesamten
Produktions- und Verarbeitungskette bilden seither die Basis für einen
hohen Standard in der Lebensmittelsicherheit \[Bundesrat 2015\].

Die Erfahrung BSE führte 1999 zum Aufbau einer nationalen
Tierverkehrsdatenbank (TVD). In Artikel 7a sowie 13–15 des
Tierseuchengesetzes \[TSG\] und in Titel 2, Abschnitt 1, 1a und 2a der
Tierseuchenverordnung \[TSV\] sind die grundlegenden gesetzlichen
Ausführungen zur Identifizierung/Kennzeichnung und der Registrierung von
Nutztieren sowie die zugehörigen Meldepflichten formuliert. Diese
orientieren sich an der europäischen Gesetzgebung zur selben Thematik
\[EUR-Lex\] (Verordnung (EU) 2016/429 zu Tierseuchen; Delegierte
Verordnung (EU) 2019/2035 über Betriebe, in denen Landtiere gehalten
werden, und für Brütereien sowie zur Rückverfolgbarkeit).

Waren ab 1999 vorerst Rinder meldepflichtig, folgten ab 2011 die
Schweine und Equiden, wenn auch die Schweine bis heute nicht in Form von
Einzeltiermeldungen. Ab 2014, respektive 2020 galt die Meldepflicht in
die TVD dann auch für Kleinwiederkäuer (Schafe und Ziegen). Zu Beginn,
2014, betraf diese nur die Schlachtbetriebe. Seit 2014 besteht auch die
Meldepflicht für Geflügel \[TVD-Verordnung, Fassung vom 1. Januar 2014,
S. 20\]. Seit dem Januar 2020 sind auch die Tierhaltenden von
Kleinwiederkäuern in das Meldewesen der Einzeltiere eingebunden
\[IdTVD-V, Anhang 1\]. Die Identifizierung und Kennzeichnung der
Klauentiere mit Ohrmarken, die Einzeltierregistrierung von Rindern,
Schafen und Ziegen in der TVD, sowie die Meldung von Tierzugängen,
Tierabgängen (Tier verlässt eine Tierhaltung lebend), Geburten, Einfuhr,
Ausfuhr, Schlachtung, Hofschlachtung und Verendung (Tier wird als nicht
mehr lebend abgemeldet), sind für alle Tierhaltenden in der Schweiz
obligatorisch \[TSG, Art. 14 und 15a\]. Die Meldungen unterliegen zudem
gesetzlichen Meldefristen \[TSV, Art. 14\].

Die TVD ist Teil einer Systemlandschaft der Bereiche Landwirtschaft,
Veterinärwesen und Lebensmittelsicherheit. Die zentrale Eingangspforte
bildet dabei das Portal Agate \[Agate\].
<a href="#fig-system-map" class="quarto-xref">Abbildung 1</a> zeigt die
IT-Systeme und Organisationen rund um die TVD und die Daten, die
zwischen ihnen fliessen.

<div id="fig-system-map">

<img src="../assets/img/tvd_system_map_de.svg" class="lightbox"
style="width:100.0%" data-fig-align="center" />

Abbildung 1: Systemlandschaft der TVD. IT-Systeme und Organisationen
rund um die Tierverkehrsdatenbank und die Datenflüsse zwischen ihnen,
gegliedert nach den Bereichen Landwirtschaft, Veterinärwesen und
Lebensmittelsicherheit.

</div>

In der Verordnung über die Identitas AG und die Tierverkehrsdatenbank
\[IdTVD-V\] werden Inhalte zum Tierverkehr und Aufgaben der Identitas AG
sowie die Zugriffsrechte auf die Daten weiter ausgeführt. Die Bedeutung
der Identifizierung/Kennzeichnung von Nutztieren geht weit über die
Seuchenthematik hinaus und fand deshalb auch Eingang in die
landwirtschaftliche Gesetzgebung \[LwG\] (Landwirtschaftsgesetz LwG
Artikel 165g, 177 und 185) und diverse zugehörige Verordnungen. Die
Daten aus dem Tierverkehr entwickelten sich zu einem unverzichtbaren
Bestandteil in der Umsetzung agrarpolitischer Massnahmen, beispielsweise
der tierbezogenen Direktzahlungen \[DZV, Titel 2, Kapitel 5, Abschnitte
7–9\], der Bestimmung der Nährstoffflüsse oder des
Agrarumweltmonitorings \[Agrarumweltmonitoring\]. Weiter dienen die
Daten auch als Grundlage für die Strukturerhebung der Landwirtschaft in
der Schweiz \[STRU\] und generell der landwirtschaftlichen Statistik
\[Agristat\]. Einige dieser Datenflüsse zeigt
<a href="#fig-system-map" class="quarto-xref">Abbildung 1</a>.

Rasch etablierte sich das Tiermeldewesen auch entlang der gesamten
Lebensmittelwertschöpfungskette. Programme mit Tierwohl-,
Rückverfolgbarkeits- und Herkunftsversprechen stützen sich darauf ab
\[Labelbase; Proviande\]. Die Vielfalt der Tierinformation aus dem
Meldewesen des Tierverkehrs spiegelt sich auch in den öffentlich
verfügbaren Datensätzen der Open Data Plattform Tierstatistik
\[Tierstatistik\].

Die technische Schnittstellenbeschreibung in diesem Dokument basiert auf
der technischen Servicebeschreibung AnimalTracing v1.32.1, sowie der
openAPI-Spezifikation v1.0 \[AnimalTracing openAPI\].

## Verweise

Schnittstellen: AnimalTracing API, Technische Servicebeschreibung
AnimalTracing

# Kurznamen und Namespaces

Im Diagramm und in den Tabellen sind Klassen, Attribute und Werte mit
Kurznamen bezeichnet, z.B. `:animal` oder `eCH-0261:LocalUnit`. Der Teil
vor dem Doppelpunkt ist ein Präfix. Es steht für den Anfang eines
weltweit eindeutigen Namens, einer sogenannten IRI, die wie eine
Webadresse aufgebaut ist.
<a href="#tbl-namespaces" class="quarto-xref">Tabelle 1</a> zeigt alle
Präfixe, die in diesem Hilfsmittel verwendet werden. Die vollständige
IRI von `genus:Cattle` lautet
<https://agriculture.ld.admin.ch/eCH-0309/1/genus/Cattle>. Eine IRI ist
in erster Linie ein Name. Ob sie sich auch aufrufen lässt, hängt davon
ab, ob ihr Herausgeber unter dieser Adresse Informationen bereitstellt.
Die IRIs dieses Hilfsmittels (mit dem Namespace
`https://agriculture.ld.admin.ch/eCH-0309/1/`) stellt das BLW auf
LINDAS, dem Linked-Data-Dienst des Bundes, bereit. Sie lassen sich
deshalb aufrufen. Präfixe wie `eCH-0261:` zeigen, dass ein Begriff aus
einem anderen Standard übernommen ist, hier aus eCH-0261 \[eCH-0261
1.1.0\]. Den Namespace legt eCH-0261 selbst fest, unter diesen IRIs ist
jedoch nichts abrufbar. Die Turtle-Spezifikation beschreibt, wie solche
[*Prefixed Names*](https://www.w3.org/TR/turtle/#prefixed-name)
aufgelöst werden \[Turtle\].

<div id="tbl-namespaces">

Tabelle 1: In eCH-0309 – Tierverkehrsdaten verwendete Namespaces.

| Präfix    | Namespace                                            |
|:----------|:-----------------------------------------------------|
| :         | https://agriculture.ld.admin.ch/eCH-0309/1/          |
| codelist: | https://agriculture.ld.admin.ch/eCH-0309/1/codelist/ |
| eCH-0261: | http://www.ech.ch/xmlns/ech-0261/1/                  |
| genus:    | https://agriculture.ld.admin.ch/eCH-0309/1/genus/    |
| schema:   | http://schema.org/                                   |
| xsd:      | http://www.w3.org/2001/XMLSchema#                    |

</div>

# Datenmodell

Das Datenmodell beschreibt die Daten der TVD auf semantischer bzw.
fachlicher Ebene. Es umfasst daher nicht alle Felder der
TVD-Schnittstelle. Umfangreiche Wertebereiche wie die Rassen werden
nicht aufgezählt. Wie die beschriebenen Attribute der TVD-Schnittstelle
entsprechen, zeigt [Anhang D](#sec-appendix-d).

<div id="fig-uml">

<img src="../assets/img/uml.png" class="lightbox"
style="width:100.0%" />

Abbildung 2: UML-Diagramm des Datenmodells von eCH-0309.

</div>

<a href="#fig-uml" class="quarto-xref">Abbildung 2</a> zeigt die Klassen
des Datenmodells und ihre Beziehungen. Jedes Rechteck stellt eine Klasse
dar. In den Klassen sind ausgewählte Attribute mit der minimalen und der
maximalen Anzahl an Werten aufgeführt: `[1..1]` bedeutet genau einen
Wert, `[0..1]` höchstens einen. Die Pfeile beschreiben die Beziehungen
zwischen zwei Klassen. Ein Pfeil führt von der Klasse, welche die
Beziehung hat, zu der Klasse, auf die verwiesen wird. Er trägt den Namen
der Beziehung, wie er in den Tabellen zu den einzelnen Klassen und in
den Daten verwendet wird. Die Anzahl gilt in Pfeilrichtung:
`:animal [1..1]` bedeutet, dass sich eine Meldung Einzeltier auf genau
ein Einzeltier bezieht. Für die Gegenrichtung ist keine Anzahl
angegeben; meist können es beliebig viele sein, so können sich auf ein
Einzeltier beliebig viele Meldungen beziehen. Wo die Anzahl von der
Nutztierart abhängt, zeigt das Diagramm den allgemeinen Fall; die
genauen Regeln stehen in den Abschnitten zu den einzelnen Klassen.
Mehrere Beziehungen zwischen denselben Klassen sind in einem Pfeil
dargestellt. Die Linie mit dem Dreieck verbindet eine Klasse mit ihrer
Oberklasse, auf die das Dreieck zeigt: Ein Wiederkäuer und ein Equide
sind je ein Einzeltier und haben zusätzlich zu den gezeigten alle
Attribute des Einzeltiers. Die Attribute sind in den Abschnitten zu den
einzelnen Klassen beschrieben, die zulässigen Werte der Wertebereiche in
<a href="#sec-code-lists" class="quarto-xref">Kapitel 4</a>.

## Rechtliche Einheit

Die rechtliche Einheit nach eCH-0108 ist eine juristische Person (z.B.
Aktiengesellschaft, GmbH), eine Personengesellschaft (z.B.
Kollektivgesellschaft) oder eine selbstständigerwerbende natürliche
Person, die dem Bundesgesetz über die Unternehmens-Identifikationsnummer
(UIDG) unterstellt ist und einen Eintrag im UID-Register aufweist. Sie
identifiziert z.B. das Steuersubjekt für Steuerbehörden oder die
beitragspflichtige Person für Sozialversicherungsbeiträge. Die
rechtliche Einheit wird mit der UID identifiziert. Das Mastersystem für
diese Daten ist das UID-Register des BFS. Die kantonalen
Landwirtschaftssysteme übernehmen die UID von dort und liefern sie an
AGIS, aus dem die TVD die Daten bezieht. Die Attribute sind in
[eCH-0108](https://ech.ch/sites/default/files/imce/eCH-Dossier/eCH-Dossier_PDF_Publikationen/Hauptdokument/STAN_d_DEF_2023-12-21_eCH-0108_V6.0.0_Unternehmensstammdaten%20Unternehmensregister.pdf),
Kapitel 3.1, beschrieben. Organisationen und Personen ohne UID erhalten
in der TVD stattdessen eine Organisationsnummer der Identitas AG
(IdTVD-V Art. 2 Bst. e<sup>quater</sup>).

### Übersicht

<div class="ech-facts">

Klasse  
[eCH-0261:LegalUnit](http://www.ech.ch/xmlns/ech-0261/1/LegalUnit)

</div>

## Tierhaltender

Tierhaltender im Sinne der TVD ist, wer eine Tierhaltung (siehe Örtliche
Einheit) auf eigene Rechnung und Gefahr führt (IdTVD-V Art. 2 Bst. a).
Bei landwirtschaftlichen Tierhaltungen ist das der Bewirtschafter des
Betriebs (LBV Art. 2 und 11a). Weil die TVD den weiteren Begriff der
Tierhaltung verwendet, sind Tierhaltende z.B. auch Betreiber von
Schlachtbetrieben oder Tierkliniken, die keine Bewirtschafter im Sinne
der LBV sind. Ein Tierhaltender kann für mehrere Tierhaltungen
verantwortlich sein, z.B. für die Produktionsstätten eines
Ganzjahresbetriebs und für einen oder mehrere Sömmerungsbetriebe.

Die Verantwortung für das Meldewesen obliegt dem Tierhaltenden für alle
Nutztierarten mit Ausnahme der Equiden. Bei Equiden liegt sie beim
Eigentümer oder bei der Eigentümerin.

### Übersicht

<div class="ech-facts">

Klasse  
[:AnimalKeeper](https://agriculture.ld.admin.ch/eCH-0309/1/AnimalKeeper)

</div>

## Örtliche Einheit

Eine örtliche Einheit nach
[eCH-0108](https://ech.ch/sites/default/files/imce/eCH-Dossier/eCH-Dossier_PDF_Publikationen/Hauptdokument/STAN_d_DEF_2023-12-21_eCH-0108_V6.0.0_Unternehmensstammdaten%20Unternehmensregister.pdf),
Kapitel 1.5, ist eine Einrichtung an einem bestimmten Ort, an der eine
wirtschaftliche Tätigkeit ausgeübt wird. Sie wird über die BUR-Nummer
identifiziert und ist immer einer rechtlichen Einheit (bzw. einem
Unternehmen) zugeordnet. Sie kann aus einem oder mehreren Gebäuden
bestehen, die jeweils über eine EGID identifiziert werden. Die der
BUR-Nummer zugewiesene EGID bezieht sich auf «das Zentrum» der örtlichen
Einheit, resp. das Hauptgebäude.

In der TVD werden die örtlichen Einheiten «Tierhaltungen» genannt. Die
Kantone erfassen die Tierhaltungen und liefern die Daten an das
Agrarpolitische Informationssystem AGIS, das vom BLW betrieben wird (TSV
Art. 7 und 18a). Die TVD bezieht die Daten aus AGIS (IdTVD-V Art. 12
Bst. a), und die Identitas AG teilt jeder Tierhaltung eine TVD-Nummer zu
(IdTVD-V Art. 15).

Der Begriff Tierhaltung ist in den Rechtsgrundlagen unterschiedlich weit
gefasst. Nach der LBV sind es die Stallungen und Einrichtungen zum
regelmässigen Halten von Tieren auf einer Produktionsstätte oder auf
einem Sömmerungs- oder Gemeinschaftsweidebetrieb (LBV Art. 11). Die TVD
verwendet den weiteren Begriff der TSV (IdTVD-V Art. 2 Bst. b). Er
umfasst neben diesen landwirtschaftlichen Tierhaltungen auch
Wanderherden, Viehhandelsunternehmen mit Stallungen, Tierkliniken,
Schlachtbetriebe, Viehmärkte und ähnliche Veranstaltungen,
nichtkommerzielle Tierhaltungen sowie Aquakulturbetriebe (TSV Art. 6
Bst. o). Um welche Art von Tierhaltung es sich handelt, zeigt die
Betriebsform.

Eine Tierhaltung ist deshalb nicht dasselbe wie ein landwirtschaftlicher
Betrieb. Ein Betrieb kann mehrere Produktionsstätten umfassen (LBV Art.
2 Abs. 2 und Art. 6). Erstreckt sich eine Produktionsstätte über mehrere
Kantone, besteht pro Kanton eine Tierhaltung (LBV Art. 11 Abs. 4). Je
nach Fall ist die örtliche Einheit mit TVD-Nummer ein ganzer Betrieb
(z.B. ein Ganzjahres- oder Sömmerungsbetrieb), eine Produktionsstätte
oder eine eigene örtliche Einheit mit der Betriebsform «Tierhaltung». In
der TVD wird nicht erfasst, zu welchem Betrieb oder welcher
Produktionsstätte eine Tierhaltung gehört. Für Auswertungen pro Betrieb
müssen die TVD-Daten deshalb über die BUR-Nummer mit den Betriebsdaten
aus AGIS verknüpft werden.

### Übersicht

<div class="ech-facts">

Klasse  
[eCH-0261:LocalUnit](http://www.ech.ch/xmlns/ech-0261/1/LocalUnit)

</div>

### Eigenschaften

Die folgende Tabelle erklärt exemplarisch einige Attribute einer
örtlichen Einheit. In der TVD sind weitere Attribute vorhanden.

<table style="width:99%;">
<colgroup>
<col style="width: 50%" />
<col style="width: 39%" />
<col style="width: 9%" />
</colgroup>
<thead>
<tr>
<th style="text-align: left;">Beschreibung</th>
<th style="text-align: left;">Details</th>
<th style="text-align: right;">Kardinalität</th>
</tr>
</thead>
<tbody>
<tr>
<td style="text-align: left;"><strong>Tierhaltender</strong> (<a
href="https://agriculture.ld.admin.ch/eCH-0309/1/animalKeeper">:animalKeeper</a>):
Tierhaltender, der die örtliche Einheit führt. In der TVD steht dafür im
Merkmal «mainUid» die UID der rechtlichen Einheit.</td>
<td style="text-align: left;"><ul>
<li>Typ: <a href="#sec-nodeshape-animalkeeper">Tierhaltender</a></li>
</ul></td>
<td style="text-align: right;">1..1</td>
</tr>
<tr>
<td style="text-align: left;"><strong>TVD-Nummer</strong> (<a
href="https://agriculture.ld.admin.ch/eCH-0309/1/tvdNumber">:tvdNumber</a>):
Nummer, unter der die TVD die örtliche Einheit (Tierhaltung) führt. Sie
ergänzt die BUR-Nummer und ist siebenstellig.</td>
<td style="text-align: left;"><ul>
<li>Typ: Ganzzahl (<a
href="http://www.w3.org/2001/XMLSchema#integer">xsd:integer</a>)</li>
<li>Wertebereich: ≥ 1000000, ≤ 9999999</li>
</ul></td>
<td style="text-align: right;">1..1</td>
</tr>
<tr>
<td style="text-align: left;"><strong>Betriebsform</strong> (<a
href="https://agriculture.ld.admin.ch/eCH-0309/1/farmType">:farmType</a>):
Betriebsform der örtlichen Einheit, wie sie der Kanton erfasst. Sie
zeigt, um welche Art von Tierhaltung es sich handelt.</td>
<td style="text-align: left;"><ul>
<li>Typ: <a
href="http://schema.org/CategoryCode">schema:CategoryCode</a>, siehe
Codeliste <a href="#sec-codelist-farmtype">Betriebsform</a></li>
</ul></td>
<td style="text-align: right;">1..1</td>
</tr>
<tr>
<td style="text-align: left;"><strong>BVD-Status</strong> (<a
href="https://agriculture.ld.admin.ch/eCH-0309/1/bvdState">:bvdState</a>):
BVD-Status der örtlichen Einheit, für die Gattung Rinder.</td>
<td style="text-align: left;"><ul>
<li>Typ: Zeichenkette (<a
href="http://www.w3.org/2001/XMLSchema#string">xsd:string</a>)</li>
<li>Werte: <code>Undefined</code>, <code>Blocked</code>,
<code>AnimalBlocked</code>, <code>NotBlocked</code>,
<code>ConditionalBlocked</code>, <code>BvdFree</code>,
<code>NotBvdFree</code>, <code>NotBvdFreeBlocked</code></li>
</ul></td>
<td style="text-align: right;">0..1</td>
</tr>
<tr>
<td style="text-align: left;"><strong>Moderhinkestatus</strong> (<a
href="https://agriculture.ld.admin.ch/eCH-0309/1/footRotState">:footRotState</a>):
Moderhinkestatus der örtlichen Einheit, für die Gattung Schafe.</td>
<td style="text-align: left;"><ul>
<li>Typ: Zeichenkette (<a
href="http://www.w3.org/2001/XMLSchema#string">xsd:string</a>)</li>
<li>Werte: <code>Undefined</code>, <code>Free</code>,
<code>NotTested</code>, <code>Blocked</code></li>
</ul></td>
<td style="text-align: right;">0..1</td>
</tr>
</tbody>
</table>

## Einzeltier

Ein einzeln identifiziertes Nutztier. In der Tierverkehrsdatenbank
werden Tiere der Kategorien Rinder, Schafe, Ziegen und Equiden als
Einzeltiere erfasst; sie werden über die Ohrmarkennummer, bei Equiden
über die UELN, eindeutig identifiziert. Für Schweine und Geflügel werden
keine Einzeltiere geführt, sondern ausschliesslich Gruppenmeldungen.
Jedes Einzeltier ist entweder ein Wiederkäuer (Rind, Schaf, Ziege) oder
ein Equide; diese Klasse beschreibt die Angaben, die für beide gelten.

### Übersicht

<div class="ech-facts">

Klasse  
[:Animal](https://agriculture.ld.admin.ch/eCH-0309/1/Animal)

</div>

### Eigenschaften

Die folgende Tabelle erklärt exemplarisch einige Attribute eines Tiers.
In der TVD sind weitere Attribute vorhanden.

<table style="width:99%;">
<colgroup>
<col style="width: 52%" />
<col style="width: 37%" />
<col style="width: 9%" />
</colgroup>
<thead>
<tr>
<th style="text-align: left;">Beschreibung</th>
<th style="text-align: left;">Details</th>
<th style="text-align: right;">Kardinalität</th>
</tr>
</thead>
<tbody>
<tr>
<td style="text-align: left;"><strong>Identifikation Mutter</strong> (<a
href="https://agriculture.ld.admin.ch/eCH-0309/1/mother">:mother</a>):
Ein Einzeltier hat höchstens ein Muttertier.</td>
<td style="text-align: left;"><ul>
<li>Typ: <a href="#sec-nodeshape-animal">Einzeltier</a></li>
</ul></td>
<td style="text-align: right;">0..1</td>
</tr>
<tr>
<td style="text-align: left;"><strong>Aktueller Standort</strong> (<a
href="https://agriculture.ld.admin.ch/eCH-0309/1/currentLocalUnit">:currentLocalUnit</a>):
Örtliche Einheit, auf der sich das Tier zurzeit befindet</td>
<td style="text-align: left;"><ul>
<li>Typ: <a href="#sec-nodeshape-localunit">Örtliche Einheit</a></li>
</ul></td>
<td style="text-align: right;">0..1</td>
</tr>
<tr>
<td style="text-align: left;"><strong>Identifikator</strong> (<a
href="https://agriculture.ld.admin.ch/eCH-0309/1/identifier">:identifier</a>):
Ohrmarkennummer, bei Equiden UELN</td>
<td style="text-align: left;"><ul>
<li>Typ: Zeichenkette (<a
href="http://www.w3.org/2001/XMLSchema#string">xsd:string</a>)</li>
<li>Länge: ≤ 15 Zeichen</li>
</ul></td>
<td style="text-align: right;">1..1</td>
</tr>
<tr>
<td style="text-align: left;"><strong>Nutztierart</strong> (<a
href="https://agriculture.ld.admin.ch/eCH-0309/1/genus">:genus</a>)</td>
<td style="text-align: left;"><ul>
<li>Typ: <a
href="http://schema.org/CategoryCode">schema:CategoryCode</a>, siehe
Codeliste <a href="#sec-codelist-genus">Nutztierart</a></li>
</ul></td>
<td style="text-align: right;">1..1</td>
</tr>
<tr>
<td style="text-align: left;"><strong>Geschlecht</strong> (<a
href="https://agriculture.ld.admin.ch/eCH-0309/1/gender">:gender</a>)</td>
<td style="text-align: left;"><ul>
<li>Typ: <a
href="http://schema.org/CategoryCode">schema:CategoryCode</a>, siehe
Codeliste <a href="#sec-codelist-gender">Geschlecht</a></li>
</ul></td>
<td style="text-align: right;">0..1</td>
</tr>
<tr>
<td style="text-align: left;"><strong>Geburtsdatum</strong> (<a
href="https://agriculture.ld.admin.ch/eCH-0309/1/dateOfBirth">:dateOfBirth</a>)</td>
<td style="text-align: left;"><ul>
<li>Typ: Datum (<a
href="http://www.w3.org/2001/XMLSchema#date">xsd:date</a>)</li>
</ul></td>
<td style="text-align: right;">0..1</td>
</tr>
<tr>
<td style="text-align: left;"><strong>Todesdatum</strong> (<a
href="https://agriculture.ld.admin.ch/eCH-0309/1/dateOfDeath">:dateOfDeath</a>)</td>
<td style="text-align: left;"><ul>
<li>Typ: Datum (<a
href="http://www.w3.org/2001/XMLSchema#date">xsd:date</a>)</li>
</ul></td>
<td style="text-align: right;">0..1</td>
</tr>
<tr>
<td style="text-align: left;"><strong>Kastriert</strong> (<a
href="https://agriculture.ld.admin.ch/eCH-0309/1/castrated">:castrated</a>):
Gibt an, ob das Tier kastriert ist. Nur für Rinder und Equiden.</td>
<td style="text-align: left;"><ul>
<li>Typ: Wahrheitswert (<a
href="http://www.w3.org/2001/XMLSchema#boolean">xsd:boolean</a>)</li>
</ul></td>
<td style="text-align: right;">0..1</td>
</tr>
<tr>
<td style="text-align: left;"><strong>Name</strong> (<a
href="https://agriculture.ld.admin.ch/eCH-0309/1/name">:name</a>): Name
des Tiers</td>
<td style="text-align: left;"><ul>
<li>Typ: Zeichenkette (<a
href="http://www.w3.org/2001/XMLSchema#string">xsd:string</a>)</li>
</ul></td>
<td style="text-align: right;">0..1</td>
</tr>
<tr>
<td style="text-align: left;"><strong>Rasse</strong> (<a
href="https://agriculture.ld.admin.ch/eCH-0309/1/breed">:breed</a>):
Rasse des Tiers. Die TVD führt für jede Nutztierart einen eigenen
Wertebereich mit mehreren Dutzend bis rund 200 Rassen. Diese Werte sind
in diesem Hilfsmittel nicht aufgeführt; massgebend sind die
Wertebereiche der TVD.</td>
<td style="text-align: left;"><ul>
<li>Typ: Zeichenkette (<a
href="http://www.w3.org/2001/XMLSchema#string">xsd:string</a>)</li>
</ul></td>
<td style="text-align: right;">0..1</td>
</tr>
</tbody>
</table>

### Regeln

Jedes Einzeltier ist entweder ein Wiederkäuer oder ein Equide.

Kastriert wird nur für Rinder und Equiden geführt, nicht für Schafe und
Ziegen.

## Wiederkäuer

Subklasse der Klasse Einzeltier für Tiere der Nutztierarten Rinder,
Schafe und Ziegen. Alle Attribute der Klasse Einzeltier gelten auch für
Wiederkäuer; diese Klasse beschreibt die zusätzlichen Angaben, die für
Equiden nicht geführt werden.

### Übersicht

<div class="ech-facts">

Klasse  
[:Ruminant](https://agriculture.ld.admin.ch/eCH-0309/1/Ruminant)

</div>

### Eigenschaften

<table style="width:99%;">
<colgroup>
<col style="width: 48%" />
<col style="width: 42%" />
<col style="width: 7%" />
</colgroup>
<thead>
<tr>
<th style="text-align: left;">Beschreibung</th>
<th style="text-align: left;">Details</th>
<th style="text-align: right;">Kardinalität</th>
</tr>
</thead>
<tbody>
<tr>
<td style="text-align: left;"><strong>Identifikation Vater</strong> (<a
href="https://agriculture.ld.admin.ch/eCH-0309/1/father">:father</a>):
Ein Wiederkäuer hat höchstens ein Vatertier.</td>
<td style="text-align: left;"><ul>
<li>Typ: <a href="#sec-nodeshape-ruminant">Wiederkäuer</a></li>
</ul></td>
<td style="text-align: right;">0..1</td>
</tr>
<tr>
<td style="text-align: left;"><strong>Nutztierart</strong> (<a
href="https://agriculture.ld.admin.ch/eCH-0309/1/genus">:genus</a>)</td>
<td style="text-align: left;"><ul>
<li>Werte:
<ul>
<li>Rindvieh (<a
href="https://agriculture.ld.admin.ch/eCH-0309/1/genus/Cattle">genus:Cattle</a>)</li>
<li>Schafe (<a
href="https://agriculture.ld.admin.ch/eCH-0309/1/genus/Sheep">genus:Sheep</a>)</li>
<li>Ziegen (<a
href="https://agriculture.ld.admin.ch/eCH-0309/1/genus/Goat">genus:Goat</a>)</li>
</ul></li>
</ul></td>
<td style="text-align: right;">1..1</td>
</tr>
<tr>
<td style="text-align: left;"><strong>Tiergeschichtestatus</strong> (<a
href="https://agriculture.ld.admin.ch/eCH-0309/1/historyState">:historyState</a>):
Status der Tiergeschichte zum Abfragedatum.</td>
<td style="text-align: left;"><ul>
<li>Typ: <a
href="http://schema.org/CategoryCode">schema:CategoryCode</a>, siehe
Codeliste <a
href="#sec-codelist-animalhistorystate">Tiergeschichtestatus</a></li>
</ul></td>
<td style="text-align: right;">1..1</td>
</tr>
<tr>
<td style="text-align: left;"><strong>Zweck</strong> (<a
href="https://agriculture.ld.admin.ch/eCH-0309/1/typeOfUse">:typeOfUse</a>)</td>
<td style="text-align: left;"><ul>
<li>Typ: <a
href="http://schema.org/CategoryCode">schema:CategoryCode</a>, siehe
Codeliste <a href="#sec-codelist-animaltypeofuse">Zweck (Rinder, Schafe,
Ziegen)</a></li>
</ul></td>
<td style="text-align: right;">0..1</td>
</tr>
<tr>
<td style="text-align: left;"><strong>LSD-Impfstatus</strong> (<a
href="https://agriculture.ld.admin.ch/eCH-0309/1/lsdVaccinationState">:lsdVaccinationState</a>):
Impfstatus gegen die Lumpy Skin Disease (LSD). Nur für Rinder.</td>
<td style="text-align: left;"><ul>
<li>Typ: Zeichenkette (<a
href="http://www.w3.org/2001/XMLSchema#string">xsd:string</a>)</li>
<li>Werte: <code>Undefined</code>, <code>Vaccinated</code></li>
</ul></td>
<td style="text-align: right;">0..1</td>
</tr>
<tr>
<td style="text-align: left;"><strong>LSD-Impfdatum</strong> (<a
href="https://agriculture.ld.admin.ch/eCH-0309/1/lsdVaccinationDate">:lsdVaccinationDate</a>):
Datum der Impfung gegen die Lumpy Skin Disease (LSD). Nur für
Rinder.</td>
<td style="text-align: left;"><ul>
<li>Typ: Datum (<a
href="http://www.w3.org/2001/XMLSchema#date">xsd:date</a>)</li>
</ul></td>
<td style="text-align: right;">0..1</td>
</tr>
</tbody>
</table>

### Regeln

Der LSD-Impfstatus und das LSD-Impfdatum werden nur für Rinder geführt,
nicht für Schafe und Ziegen.

## Equide

Subklasse der Klasse Einzeltier für Tiere der Gattung Equiden (Pferd,
Maultier, Maulesel, Esel). Alle Attribute der Klasse Einzeltier gelten
auch für Equiden; diese Klasse beschreibt ausschliesslich die
zusätzlichen, equidenspezifischen Angaben. Die Verantwortung für das
Meldewesen liegt bei Equiden nicht beim Tierhaltenden, sondern bei der
Eigentümerin oder beim Eigentümer. Ein Eigentümer ist die rechtliche
Einheit, in deren Eigentum Equiden sind; der Begriff wird nur für
Equideneigentümer geführt.

### Übersicht

<div class="ech-facts">

Klasse  
[:Equid](https://agriculture.ld.admin.ch/eCH-0309/1/Equid)

</div>

### Eigenschaften

<table style="width:99%;">
<colgroup>
<col style="width: 49%" />
<col style="width: 41%" />
<col style="width: 8%" />
</colgroup>
<thead>
<tr>
<th style="text-align: left;">Beschreibung</th>
<th style="text-align: left;">Details</th>
<th style="text-align: right;">Kardinalität</th>
</tr>
</thead>
<tbody>
<tr>
<td style="text-align: left;"><strong>Eigentümer oder
Eigentümerin</strong> (<a
href="https://agriculture.ld.admin.ch/eCH-0309/1/owner">:owner</a>): Die
rechtliche Einheit, in deren Eigentum der Equide steht. Bei Equiden
liegt die Verantwortung für das Meldewesen beim Eigentümer und nicht
beim Tierhaltenden.</td>
<td style="text-align: left;"><ul>
<li>Typ: <a href="#sec-nodeshape-legalunit">Rechtliche Einheit</a></li>
</ul></td>
<td style="text-align: right;">1..1</td>
</tr>
<tr>
<td style="text-align: left;"><strong>Identifikation genetische
Mutter</strong> (<a
href="https://agriculture.ld.admin.ch/eCH-0309/1/geneticMother">:geneticMother</a>):
Ein Equide hat höchstens eine genetische Mutter.</td>
<td style="text-align: left;"><ul>
<li>Typ: <a href="#sec-nodeshape-equid">Equide</a></li>
</ul></td>
<td style="text-align: right;">0..1</td>
</tr>
<tr>
<td style="text-align: left;"><strong>Nutztierart</strong> (<a
href="https://agriculture.ld.admin.ch/eCH-0309/1/genus">:genus</a>)</td>
<td style="text-align: left;"><ul>
<li>Pflichtwert: <a
href="https://agriculture.ld.admin.ch/eCH-0309/1/genus/Equid">genus:Equid</a></li>
</ul></td>
<td style="text-align: right;">1..1</td>
</tr>
<tr>
<td style="text-align: left;"><strong>Grössenkategorie</strong> (<a
href="https://agriculture.ld.admin.ch/eCH-0309/1/withersClass">:withersClass</a>)</td>
<td style="text-align: left;"><ul>
<li>Typ: <a
href="http://schema.org/CategoryCode">schema:CategoryCode</a>, siehe
Codeliste <a
href="#sec-codelist-equidwithersclass">Grössenkategorie</a></li>
</ul></td>
<td style="text-align: right;">1..1</td>
</tr>
<tr>
<td style="text-align: left;"><strong>Meldestatus</strong> (<a
href="https://agriculture.ld.admin.ch/eCH-0309/1/notificationState">:notificationState</a>):
Equiden führen anstelle des Tiergeschichtestatus einen eigenen
Meldestatus.</td>
<td style="text-align: left;"><ul>
<li>Typ: <a
href="http://schema.org/CategoryCode">schema:CategoryCode</a>, siehe
Codeliste <a href="#sec-codelist-equidnotificationstate">Meldestatus
Equide</a></li>
</ul></td>
<td style="text-align: right;">1..1</td>
</tr>
<tr>
<td style="text-align: left;"><strong>Zweck</strong> (<a
href="https://agriculture.ld.admin.ch/eCH-0309/1/typeOfEquidUsage">:typeOfEquidUsage</a>):
Equiden verwenden einen eigenen Wertebereich: Heimtier oder
Nutztier.</td>
<td style="text-align: left;"><ul>
<li>Typ: <a
href="http://schema.org/CategoryCode">schema:CategoryCode</a>, siehe
Codeliste <a href="#sec-codelist-equidtypeofusage">Zweck
(Equiden)</a></li>
</ul></td>
<td style="text-align: right;">1..1</td>
</tr>
<tr>
<td style="text-align: left;"><strong>Equidenart</strong> (<a
href="https://agriculture.ld.admin.ch/eCH-0309/1/species">:species</a>)</td>
<td style="text-align: left;"><ul>
<li>Typ: <a
href="http://schema.org/CategoryCode">schema:CategoryCode</a>, siehe
Codeliste <a href="#sec-codelist-equidspecies">Equidenart</a></li>
</ul></td>
<td style="text-align: right;">1..1</td>
</tr>
<tr>
<td style="text-align: left;"><strong>Mikrochipnummer</strong> (<a
href="https://agriculture.ld.admin.ch/eCH-0309/1/microchipNumber">:microchipNumber</a>):
Nummer des implantierten Mikrochips, über den der Equide zusätzlich zur
UELN identifiziert werden kann</td>
<td style="text-align: left;"><ul>
<li>Typ: Zeichenkette (<a
href="http://www.w3.org/2001/XMLSchema#string">xsd:string</a>)</li>
</ul></td>
<td style="text-align: right;">0..1</td>
</tr>
<tr>
<td style="text-align: left;"><strong>Geburtsort</strong> (<a
href="https://agriculture.ld.admin.ch/eCH-0309/1/placeOfBirth">:placeOfBirth</a>):
Ort, an dem der Equide geboren wurde, als Freitext (z.B. ein Orts- oder
Flurname). Bei Wiederkäuern ergibt sich der Geburtsort aus der örtlichen
Einheit der Geburtsmeldung.</td>
<td style="text-align: left;"><ul>
<li>Typ: Zeichenkette (<a
href="http://www.w3.org/2001/XMLSchema#string">xsd:string</a>)</li>
</ul></td>
<td style="text-align: right;">0..1</td>
</tr>
</tbody>
</table>

## Meldung Einzeltier

Ein Ereignis, das ein Einzeltier betrifft. Als Ereignisse gelten
Bewegungsmeldungen, Meldungen von Grunddaten, Änderungen einzelner
Attribute der Grunddaten sowie finale Meldungen. Bei Wiederkäuern
bezieht sich eine Meldung immer auf die örtliche Einheit, auf der das
Ereignis stattgefunden hat, und kann zusätzlich die örtliche Einheit der
Herkunft angeben; gemeldet wird sie durch die berechtigten Personen der
Tierhaltung. Bei Equiden liegt die Verantwortung für das Meldewesen beim
Eigentümer oder bei der Eigentümerin: Eine Meldung bezieht sich immer
auf den verantwortlichen Equideneigentümer, eine örtliche Einheit ist
nicht in jedem Fall angegeben.

### Übersicht

<div class="ech-facts">

Klasse  
[:AnimalNotification](https://agriculture.ld.admin.ch/eCH-0309/1/AnimalNotification)

</div>

### Eigenschaften

<table style="width:99%;">
<colgroup>
<col style="width: 53%" />
<col style="width: 37%" />
<col style="width: 9%" />
</colgroup>
<thead>
<tr>
<th style="text-align: left;">Beschreibung</th>
<th style="text-align: left;">Details</th>
<th style="text-align: right;">Kardinalität</th>
</tr>
</thead>
<tbody>
<tr>
<td style="text-align: left;"><strong>Einzeltier</strong> (<a
href="https://agriculture.ld.admin.ch/eCH-0309/1/animal">:animal</a>):
Einzeltier, auf das sich die Meldung bezieht. Zu jedem Einzeltier gibt
es mindestens eine Meldung, z.B. die Geburt, den Import oder einen
Zugang.</td>
<td style="text-align: left;"><ul>
<li>Typ: <a href="#sec-nodeshape-animal">Einzeltier</a></li>
</ul></td>
<td style="text-align: right;">1..1</td>
</tr>
<tr>
<td style="text-align: left;"><strong>Örtliche Einheit</strong> (<a
href="https://agriculture.ld.admin.ch/eCH-0309/1/localUnit">:localUnit</a>):
BUR-Nummer der örtlichen Einheit, auf die sich die Meldung bezieht. Bei
Wiederkäuern zwingend, bei Equiden optional.</td>
<td style="text-align: left;"><ul>
<li>Typ: <a href="#sec-nodeshape-localunit">Örtliche Einheit</a></li>
</ul></td>
<td style="text-align: right;">0..1</td>
</tr>
<tr>
<td style="text-align: left;"><strong>Herkunft</strong> (<a
href="https://agriculture.ld.admin.ch/eCH-0309/1/originLocalUnit">:originLocalUnit</a>):
BUR-Nummer der örtlichen Einheit von der das Tier kommt</td>
<td style="text-align: left;"><ul>
<li>Typ: <a href="#sec-nodeshape-localunit">Örtliche Einheit</a></li>
</ul></td>
<td style="text-align: right;">0..1</td>
</tr>
<tr>
<td style="text-align: left;"><strong>Eigentümer oder
Eigentümerin</strong> (<a
href="https://agriculture.ld.admin.ch/eCH-0309/1/owner">:owner</a>):
Equideneigentümer, der für die Meldung verantwortlich ist. Nur für
Equiden, bei diesen zwingend.</td>
<td style="text-align: left;"><ul>
<li>Typ: <a href="#sec-nodeshape-legalunit">Rechtliche Einheit</a></li>
</ul></td>
<td style="text-align: right;">0..1</td>
</tr>
<tr>
<td style="text-align: left;"><strong>ID</strong> (<a
href="https://agriculture.ld.admin.ch/eCH-0309/1/id">:id</a>):
Eindeutiger Identifikator der Bewegung, der durch das System vergeben
wird.</td>
<td style="text-align: left;"><ul>
<li>Typ: Zeichenkette (<a
href="http://www.w3.org/2001/XMLSchema#string">xsd:string</a>)</li>
</ul></td>
<td style="text-align: right;">1..1</td>
</tr>
<tr>
<td style="text-align: left;"><strong>Nutztierart</strong> (<a
href="https://agriculture.ld.admin.ch/eCH-0309/1/genus">:genus</a>)</td>
<td style="text-align: left;"><ul>
<li>Typ: <a
href="http://schema.org/CategoryCode">schema:CategoryCode</a>, siehe
Codeliste <a href="#sec-codelist-genus">Nutztierart</a></li>
</ul></td>
<td style="text-align: right;">1..1</td>
</tr>
<tr>
<td style="text-align: left;"><strong>Meldungstyp</strong> (<a
href="https://agriculture.ld.admin.ch/eCH-0309/1/notificationType">:notificationType</a>)</td>
<td style="text-align: left;"><ul>
<li>Typ: <a
href="http://schema.org/CategoryCode">schema:CategoryCode</a>, siehe
Codeliste <a href="#sec-codelist-notificationtype">Bewegungstyp</a></li>
</ul></td>
<td style="text-align: right;">1..1</td>
</tr>
<tr>
<td style="text-align: left;"><strong>Ereignisdatum</strong> (<a
href="https://agriculture.ld.admin.ch/eCH-0309/1/eventDate">:eventDate</a>):
Datum, an dem das Ereignis stattgefunden hat</td>
<td style="text-align: left;"><ul>
<li>Typ: Datum (<a
href="http://www.w3.org/2001/XMLSchema#date">xsd:date</a>)</li>
</ul></td>
<td style="text-align: right;">1..1</td>
</tr>
<tr>
<td style="text-align: left;"><strong>Meldedatum</strong> (<a
href="https://agriculture.ld.admin.ch/eCH-0309/1/notificationDate">:notificationDate</a>):
Datum, an dem das Ereignis gemeldet wurde</td>
<td style="text-align: left;"><ul>
<li>Typ: Datum (<a
href="http://www.w3.org/2001/XMLSchema#date">xsd:date</a>)</li>
</ul></td>
<td style="text-align: right;">1..1</td>
</tr>
</tbody>
</table>

### Regeln

Eine Meldung zu einem Equiden bezieht sich auf genau einen
Equideneigentümer.

Eine Meldung zu einem Wiederkäuer bezieht sich auf genau eine örtliche
Einheit und gibt keinen Eigentümer an.

## Gruppenmeldung

Eine Gruppenmeldung ist ein Ereignis für eine nicht eindeutig
identifizierbare Tiergruppe. Gruppenmeldungen werden für Tiere der
Nutztierarten Schweine und Geflügel erfasst. Die Individuen einer
Tiergruppe sind deshalb nicht bekannt. Eine Meldung bezieht sich immer
auf die örtliche Einheit, auf der das Ereignis stattgefunden hat. Die
Ereignisse werden durch die Personen gemeldet, die für die örtliche
Einheit meldeberechtigt sind. Die Ereignisse umfassen
Einstallungsmeldungen bei Geflügel, Bewegungsmeldungen bei Schweinen
sowie Schlachtungsmeldungen von Schweinen (in Stück) und Geflügelgruppen
(in kg).

### Übersicht

<div class="ech-facts">

Klasse  
[:GroupNotification](https://agriculture.ld.admin.ch/eCH-0309/1/GroupNotification)

</div>

### Eigenschaften

<table style="width:99%;">
<colgroup>
<col style="width: 52%" />
<col style="width: 37%" />
<col style="width: 9%" />
</colgroup>
<thead>
<tr>
<th style="text-align: left;">Beschreibung</th>
<th style="text-align: left;">Details</th>
<th style="text-align: right;">Kardinalität</th>
</tr>
</thead>
<tbody>
<tr>
<td style="text-align: left;"><strong>Örtliche Einheit</strong> (<a
href="https://agriculture.ld.admin.ch/eCH-0309/1/localUnit">:localUnit</a>):
BUR-Nummer der örtlichen Einheit</td>
<td style="text-align: left;"><ul>
<li>Typ: <a href="#sec-nodeshape-localunit">Örtliche Einheit</a></li>
</ul></td>
<td style="text-align: right;">1..1</td>
</tr>
<tr>
<td style="text-align: left;"><strong>Herkunft</strong> (<a
href="https://agriculture.ld.admin.ch/eCH-0309/1/originLocalUnit">:originLocalUnit</a>):
BUR-Nummer der örtlichen Einheit von der das Tier kommt</td>
<td style="text-align: left;"><ul>
<li>Typ: <a href="#sec-nodeshape-localunit">Örtliche Einheit</a></li>
</ul></td>
<td style="text-align: right;">0..1</td>
</tr>
<tr>
<td style="text-align: left;"><strong>ID</strong> (<a
href="https://agriculture.ld.admin.ch/eCH-0309/1/id">:id</a>): Pro
Nutztierart eindeutiger Identifikator der Bewegung, der durch das System
vergeben wird.</td>
<td style="text-align: left;"><ul>
<li>Typ: Zeichenkette (<a
href="http://www.w3.org/2001/XMLSchema#string">xsd:string</a>)</li>
</ul></td>
<td style="text-align: right;">1..1</td>
</tr>
<tr>
<td style="text-align: left;"><strong>Nutztierart</strong> (<a
href="https://agriculture.ld.admin.ch/eCH-0309/1/genus">:genus</a>)</td>
<td style="text-align: left;"><ul>
<li>Typ: <a
href="http://schema.org/CategoryCode">schema:CategoryCode</a>, siehe
Codeliste <a href="#sec-codelist-genus">Nutztierart</a></li>
</ul></td>
<td style="text-align: right;">1..1</td>
</tr>
<tr>
<td style="text-align: left;"><strong>Gruppeninformation</strong> (<a
href="https://agriculture.ld.admin.ch/eCH-0309/1/groupInformation">:groupInformation</a>):
Nur für Geflügel, nicht für Schweine: Bei Einstallungsmeldungen ist eine
Gruppeninformation anzugeben.</td>
<td style="text-align: left;"><ul>
<li>Typ: Zeichenkette (<a
href="http://www.w3.org/2001/XMLSchema#string">xsd:string</a>)</li>
</ul></td>
<td style="text-align: right;">0..1</td>
</tr>
<tr>
<td style="text-align: left;"><strong>Meldungstyp</strong> (<a
href="https://agriculture.ld.admin.ch/eCH-0309/1/notificationType">:notificationType</a>)</td>
<td style="text-align: left;"><ul>
<li>Typ: <a
href="http://schema.org/CategoryCode">schema:CategoryCode</a>, siehe
Codeliste <a href="#sec-codelist-notificationtype">Bewegungstyp</a></li>
</ul></td>
<td style="text-align: right;">1..1</td>
</tr>
<tr>
<td style="text-align: left;"><strong>Ereignisdatum</strong> (<a
href="https://agriculture.ld.admin.ch/eCH-0309/1/eventDate">:eventDate</a>):
Datum, an dem das Ereignis stattgefunden hat</td>
<td style="text-align: left;"><ul>
<li>Typ: Datum (<a
href="http://www.w3.org/2001/XMLSchema#date">xsd:date</a>)</li>
</ul></td>
<td style="text-align: right;">1..1</td>
</tr>
<tr>
<td style="text-align: left;"><strong>Meldedatum</strong> (<a
href="https://agriculture.ld.admin.ch/eCH-0309/1/notificationDate">:notificationDate</a>):
Datum, an dem das Ereignis gemeldet wurde</td>
<td style="text-align: left;"><ul>
<li>Typ: Datum (<a
href="http://www.w3.org/2001/XMLSchema#date">xsd:date</a>)</li>
</ul></td>
<td style="text-align: right;">1..1</td>
</tr>
<tr>
<td style="text-align: left;"><strong>Anzahl</strong> (<a
href="https://agriculture.ld.admin.ch/eCH-0309/1/count">:count</a>):
Anzahl Tiere, die in einer Bewegung verstellt wurden
(Schweine/Geflügel)</td>
<td style="text-align: left;"><ul>
<li>Typ: Ganzzahl (<a
href="http://www.w3.org/2001/XMLSchema#integer">xsd:integer</a>)</li>
</ul></td>
<td style="text-align: right;">0..1</td>
</tr>
<tr>
<td style="text-align: left;"><strong>Gewicht</strong> (<a
href="https://agriculture.ld.admin.ch/eCH-0309/1/weight">:weight</a>):
Nur für Geflügel: Gesamtgewicht der Tiergruppe in kg bei
Schlachtungsmeldungen. Schlachtungen von Schweinen werden in Stück
gemeldet (Anzahl).</td>
<td style="text-align: left;"><ul>
<li>Typ: Ganzzahl (<a
href="http://www.w3.org/2001/XMLSchema#integer">xsd:integer</a>)</li>
</ul></td>
<td style="text-align: right;">0..1</td>
</tr>
<tr>
<td style="text-align: left;"><strong>Zweck</strong> (<a
href="https://agriculture.ld.admin.ch/eCH-0309/1/typeOfUse">:typeOfUse</a>):
Nutzungsart der Tiergruppe (bei Einzeltieren wird die Nutzungsart auf
der Klasse «Einzeltier» geführt)</td>
<td style="text-align: left;"><ul>
<li>Typ: <a
href="http://schema.org/CategoryCode">schema:CategoryCode</a>, siehe
Codeliste <a href="#sec-codelist-animaltypeofuse">Zweck (Rinder, Schafe,
Ziegen)</a></li>
</ul></td>
<td style="text-align: right;">0..1</td>
</tr>
<tr>
<td style="text-align: left;"><strong>Alter</strong> (<a
href="https://agriculture.ld.admin.ch/eCH-0309/1/age">:age</a>): Nur für
Geflügel, nicht für Schweine: Bei Einstallungsmeldungen ist das Alter in
Wochen anzugeben.</td>
<td style="text-align: left;"><ul>
<li>Typ: Ganzzahl (<a
href="http://www.w3.org/2001/XMLSchema#integer">xsd:integer</a>)</li>
</ul></td>
<td style="text-align: right;">0..1</td>
</tr>
</tbody>
</table>

## Aufenthalt

Der Zeitraum, während dem sich ein Einzeltier auf einer örtlichen
Einheit befindet. Die TVD leitet die Aufenthalte aus den Zugangs- und
Abgangsmeldungen ab. Aneinandergereiht ergeben sie den Verlauf eines
Tiers, wie er etwa für die Rückverfolgung im Seuchenfall benötigt wird.
Ein Aufenthalt ohne Abgangsdatum dauert noch an. Bei Equiden kann ein
Aufenthalt im Ausland liegen; dann ist keine örtliche Einheit angegeben.

### Übersicht

<div class="ech-facts">

Klasse  
[:Stay](https://agriculture.ld.admin.ch/eCH-0309/1/Stay)

</div>

### Eigenschaften

<table style="width:99%;">
<colgroup>
<col style="width: 50%" />
<col style="width: 39%" />
<col style="width: 9%" />
</colgroup>
<thead>
<tr>
<th style="text-align: left;">Beschreibung</th>
<th style="text-align: left;">Details</th>
<th style="text-align: right;">Kardinalität</th>
</tr>
</thead>
<tbody>
<tr>
<td style="text-align: left;"><strong>Einzeltier</strong> (<a
href="https://agriculture.ld.admin.ch/eCH-0309/1/animal">:animal</a>):
Einzeltier, das sich auf der örtlichen Einheit aufhält</td>
<td style="text-align: left;"><ul>
<li>Typ: <a href="#sec-nodeshape-animal">Einzeltier</a></li>
</ul></td>
<td style="text-align: right;">1..1</td>
</tr>
<tr>
<td style="text-align: left;"><strong>Örtliche Einheit</strong> (<a
href="https://agriculture.ld.admin.ch/eCH-0309/1/localUnit">:localUnit</a>):
Örtliche Einheit, auf der sich das Tier aufhält. Fehlt bei einem
Aufenthalt im Ausland.</td>
<td style="text-align: left;"><ul>
<li>Typ: <a href="#sec-nodeshape-localunit">Örtliche Einheit</a></li>
</ul></td>
<td style="text-align: right;">0..1</td>
</tr>
<tr>
<td style="text-align: left;"><strong>Zugangsdatum</strong> (<a
href="https://agriculture.ld.admin.ch/eCH-0309/1/dateOfArrival">:dateOfArrival</a>):
Datum, an dem das Tier auf die örtliche Einheit gekommen ist</td>
<td style="text-align: left;"><ul>
<li>Typ: Datum (<a
href="http://www.w3.org/2001/XMLSchema#date">xsd:date</a>)</li>
</ul></td>
<td style="text-align: right;">1..1</td>
</tr>
<tr>
<td style="text-align: left;"><strong>Abgangsdatum</strong> (<a
href="https://agriculture.ld.admin.ch/eCH-0309/1/dateOfLeaving">:dateOfLeaving</a>):
Datum, an dem das Tier die örtliche Einheit verlassen hat. Fehlt es,
hält sich das Tier noch dort auf.</td>
<td style="text-align: left;"><ul>
<li>Typ: Datum (<a
href="http://www.w3.org/2001/XMLSchema#date">xsd:date</a>)</li>
</ul></td>
<td style="text-align: right;">0..1</td>
</tr>
<tr>
<td style="text-align: left;"><strong>Im Ausland</strong> (<a
href="https://agriculture.ld.admin.ch/eCH-0309/1/abroad">:abroad</a>):
Nur für Equiden: gibt an, ob sich der Equide während des Aufenthalts im
Ausland befand</td>
<td style="text-align: left;"><ul>
<li>Typ: Wahrheitswert (<a
href="http://www.w3.org/2001/XMLSchema#boolean">xsd:boolean</a>)</li>
</ul></td>
<td style="text-align: right;">0..1</td>
</tr>
</tbody>
</table>

# Wertebereiche

Die folgenden Wertebereiche legen die zulässigen Werte der
entsprechenden Attribute des Datenmodells fest
(<a href="#sec-data-model" class="quarto-xref">Kapitel 3</a>). Jeder
Wertebereich ist als `schema:CategoryCodeSet` modelliert und jeder
seiner Werte als `schema:CategoryCode`. Wie die Codes den Enumerationen
der TVD-Schnittstelle entsprechen, zeigt [Anhang D](#sec-appendix-d).

## Betriebsform

Betriebsformen, die eine örtliche Einheit mit TVD-Nummer haben kann.

<div id="tbl-codelist-farmtype">

Tabelle 2: Werte der Codeliste Betriebsform.

| Code | Name | Beschreibung |
|:---|:---|:---|
| [`0`](https://agriculture.ld.admin.ch/eCH-0309/1/farmtype/0) | Unbekannt | Code der TVD-Schnittstelle für eine unbekannte Betriebsform |
| [`1`](https://agriculture.ld.admin.ch/eCH-0309/1/farmtype/1) | Ganzjahresbetrieb | Betrieb nach LBV Art. 6 |
| [`2`](https://agriculture.ld.admin.ch/eCH-0309/1/farmtype/2) | Produktionsstätte | Produktionsstätte nach LBV Art. 6 Abs. 2 |
| [`4`](https://agriculture.ld.admin.ch/eCH-0309/1/farmtype/4) | Gemeinschaftsweidebetrieb | Gemeinschaftsweidebetrieb nach LBV Art. 8 |
| [`5`](https://agriculture.ld.admin.ch/eCH-0309/1/farmtype/5) | Sömmerungsbetrieb | Sömmerungsbetrieb nach LBV Art. 9 |
| [`6`](https://agriculture.ld.admin.ch/eCH-0309/1/farmtype/6) | Betriebsgemeinschaft | Betriebsgemeinschaft nach LBV Art. 10 |
| [`9`](https://agriculture.ld.admin.ch/eCH-0309/1/farmtype/9) | Viehhandelsunternehmen mit Stallungen und Einrichtungen zum Halten von Tieren | Tierhaltung nach TSV Art. 6 Bst. o Ziff. 3 |
| [`10`](https://agriculture.ld.admin.ch/eCH-0309/1/farmtype/10) | Wanderherde | Tierhaltung nach TSV Art. 6 Bst. o Ziff. 2 |
| [`11`](https://agriculture.ld.admin.ch/eCH-0309/1/farmtype/11) | Tierklinik | Tierhaltung nach TSV Art. 6 Bst. o Ziff. 3 |
| [`12`](https://agriculture.ld.admin.ch/eCH-0309/1/farmtype/12) | Schlachtbetrieb | Tierhaltung nach TSV Art. 6 Bst. o Ziff. 3 |
| [`13`](https://agriculture.ld.admin.ch/eCH-0309/1/farmtype/13) | Viehmarkt, Viehauktion, Viehausstellung und ähnliche Veranstaltung | Tierhaltung nach TSV Art. 6 Bst. o Ziff. 4 |
| [`14`](https://agriculture.ld.admin.ch/eCH-0309/1/farmtype/14) | Betriebszweiggemeinschaft | Betriebszweiggemeinschaft nach LBV Art. 12 |
| [`15`](https://agriculture.ld.admin.ch/eCH-0309/1/farmtype/15) | Nichtkommerzielle Tierhaltung | Tierhaltung nach TSV Art. 6 Bst. o Ziff. 5 |
| [`20`](https://agriculture.ld.admin.ch/eCH-0309/1/farmtype/20) | Tierhaltung | Tierhaltung nach LBV Art. 11 |

</div>

## Bewegungstyp

Art einer Meldung zu einem Einzeltier, z. B. eine Bewegung, eine Geburt
oder eine Schlachtung.

<div id="tbl-codelist-notificationtype">

Tabelle 3: Werte der Codeliste Bewegungstyp.

| Code | Name | Beschreibung |
|:---|:---|:---|
| [`Arrival`](https://agriculture.ld.admin.ch/eCH-0309/1/notificationtype/Arrival) | Zugang | Nicht für Equiden |
| [`Birth`](https://agriculture.ld.admin.ch/eCH-0309/1/notificationtype/Birth) | Geburt | Lebendgeburt eines Tiers |
| [`DayStay`](https://agriculture.ld.admin.ch/eCH-0309/1/notificationtype/DayStay) | Tagesaufenthalt | Nicht für Equiden |
| [`DeathBirth`](https://agriculture.ld.admin.ch/eCH-0309/1/notificationtype/DeathBirth) | Totgeburt | Nicht für Equiden |
| [`Deceased`](https://agriculture.ld.admin.ch/eCH-0309/1/notificationtype/Deceased) | Verendung | Bei Equiden: Euthanasierung |
| [`Export`](https://agriculture.ld.admin.ch/eCH-0309/1/notificationtype/Export) | Ausfuhr | Bei Equiden: Standortwechsel ins Ausland |
| [`FirstRegistration`](https://agriculture.ld.admin.ch/eCH-0309/1/notificationtype/FirstRegistration) | Erstregistrierung | Nur für Schafe und Ziegen |
| [`Import`](https://agriculture.ld.admin.ch/eCH-0309/1/notificationtype/Import) | Einfuhr | Einfuhr eines Tiers aus dem Ausland |
| [`ImportAfterExport`](https://agriculture.ld.admin.ch/eCH-0309/1/notificationtype/ImportAfterExport) | Einfuhr nach Ausfuhr | Nicht für Equiden |
| [`Leaving`](https://agriculture.ld.admin.ch/eCH-0309/1/notificationtype/Leaving) | Abgang | Nicht für Equiden |
| [`LocationChange`](https://agriculture.ld.admin.ch/eCH-0309/1/notificationtype/LocationChange) | Standortwechsel | Nur für Equiden |
| [`OnFarmSlaughter`](https://agriculture.ld.admin.ch/eCH-0309/1/notificationtype/OnFarmSlaughter) | Hofschlachtung | Nicht für Equiden |
| [`Slaughter`](https://agriculture.ld.admin.ch/eCH-0309/1/notificationtype/Slaughter) | Schlachtung | Schlachtung in einem Schlachtbetrieb |

</div>

## Equidenart

Einteilung der Equiden in Pferd, Esel und die beiden Kreuzungen Maultier
und Maulesel.

<div id="tbl-codelist-equidspecies">

Tabelle 4: Werte der Codeliste Equidenart.

| Code | Name | Beschreibung |
|:---|:---|:---|
| [`Donkey`](https://agriculture.ld.admin.ch/eCH-0309/1/equidspecies/Donkey) | Esel | Hausesel (Equus asinus) |
| [`Hinny`](https://agriculture.ld.admin.ch/eCH-0309/1/equidspecies/Hinny) | Maulesel | Kreuzung aus Pferdehengst und Eselstute |
| [`Horse`](https://agriculture.ld.admin.ch/eCH-0309/1/equidspecies/Horse) | Pferd | Hauspferd (Equus caballus) |
| [`Mule`](https://agriculture.ld.admin.ch/eCH-0309/1/equidspecies/Mule) | Maultier | Kreuzung aus Eselhengst und Pferdestute |

</div>

## Geschlecht

Geschlecht eines Einzeltiers.

<div id="tbl-codelist-gender">

Tabelle 5: Werte der Codeliste Geschlecht.

| Code | Name | Beschreibung |
|:---|:---|:---|
| [`Female`](https://agriculture.ld.admin.ch/eCH-0309/1/gender/Female) | Weiblich | Weibliches Tier |
| [`Male`](https://agriculture.ld.admin.ch/eCH-0309/1/gender/Male) | Männlich | Männliches Tier |

</div>

## Grössenkategorie

Einteilung der Equiden in zwei Kategorien nach ihrer Widerristhöhe.

<div id="tbl-codelist-equidwithersclass">

Tabelle 6: Werte der Codeliste Grössenkategorie.

| Code | Name | Beschreibung |
|:---|:---|:---|
| [`GreaterThan148cm`](https://agriculture.ld.admin.ch/eCH-0309/1/equidwithersclass/GreaterThan148cm) | Widerristhöhe über 148 cm | Equiden mit einer Widerristhöhe von mehr als 148 cm |
| [`LessOrEqualThan148cm`](https://agriculture.ld.admin.ch/eCH-0309/1/equidwithersclass/LessOrEqualThan148cm) | Widerristhöhe bis 148 cm | Equiden mit einer Widerristhöhe von höchstens 148 cm |

</div>

## Meldestatus Equide

Stand der Meldungen zu einem Equiden: ob ein Standortwechsel oder eine
Eigentumsübernahme noch hängig ist.

<div id="tbl-codelist-equidnotificationstate">

Tabelle 7: Werte der Codeliste Meldestatus Equide.

| Code | Name | Beschreibung |
|:---|:---|:---|
| [`LocationChangeAndAcquisitionPending`](https://agriculture.ld.admin.ch/eCH-0309/1/equidnotificationstate/LocationChangeAndAcquisitionPending) | Standortwechsel und Eigentumsübernahme hängig | Die Meldungen eines Standortwechsels und einer Eigentumsübernahme sind noch nicht abgeschlossen |
| [`LocationChangePending`](https://agriculture.ld.admin.ch/eCH-0309/1/equidnotificationstate/LocationChangePending) | Standortwechsel hängig | Die Meldung eines Standortwechsels ist noch nicht abgeschlossen |
| [`Ok`](https://agriculture.ld.admin.ch/eCH-0309/1/equidnotificationstate/Ok) | OK | Für den Equiden ist keine Meldung hängig |
| [`OwnershipAcquisitionPending`](https://agriculture.ld.admin.ch/eCH-0309/1/equidnotificationstate/OwnershipAcquisitionPending) | Eigentumsübernahme hängig | Die Meldung einer Eigentumsübernahme ist noch nicht abgeschlossen |

</div>

## Nutztierart

Nutztierarten, deren Tiere in der TVD registriert und deren Bewegungen
gemeldet werden.

<div id="tbl-codelist-genus">

Tabelle 8: Werte der Codeliste Nutztierart.

| Code | Name | Beschreibung |
|:---|:---|:---|
| [`Cattle`](https://agriculture.ld.admin.ch/eCH-0309/1/genus/Cattle) | Rindvieh | Tiere der Rindergattung (*Bos*) und Wasserbüffel (*Bubalus bubalis*) |
| [`Equid`](https://agriculture.ld.admin.ch/eCH-0309/1/genus/Equid) | Equiden | Tiere der Pferdegattung (Pferd, Maultier, Maulesel, Esel) |
| [`Goat`](https://agriculture.ld.admin.ch/eCH-0309/1/genus/Goat) | Ziegen | Hausziegen |
| [`Pig`](https://agriculture.ld.admin.ch/eCH-0309/1/genus/Pig) | Schweine | Hausschweine |
| [`Poultry`](https://agriculture.ld.admin.ch/eCH-0309/1/genus/Poultry) | Geflügel | Hausgeflügel, z. B. Hühner, Truthühner, Enten und Gänse |
| [`Sheep`](https://agriculture.ld.admin.ch/eCH-0309/1/genus/Sheep) | Schafe | Hausschafe |

</div>

## Tiergeschichtestatus

Status der Tiergeschichte eines Einzeltiers zum Abfragedatum. Nicht
relevant für Equiden.

<div id="tbl-codelist-animalhistorystate">

Tabelle 9: Werte der Codeliste Tiergeschichtestatus.

| Code | Name | Beschreibung |
|:---|:---|:---|
| [`Lost`](https://agriculture.ld.admin.ch/eCH-0309/1/animalhistorystate/Lost) | Verschollen | Der Verbleib des Tiers ist unbekannt |
| [`NotDefined`](https://agriculture.ld.admin.ch/eCH-0309/1/animalhistorystate/NotDefined) | Nicht definiert | Für die Tiergeschichte ist kein Status festgelegt |
| [`NotOk`](https://agriculture.ld.admin.ch/eCH-0309/1/animalhistorystate/NotOk) | Fehlerhaft | Die Tiergeschichte enthält Fehler oder Lücken |
| [`Ok`](https://agriculture.ld.admin.ch/eCH-0309/1/animalhistorystate/Ok) | OK | Die Tiergeschichte ist vollständig und korrekt |
| [`TemporaryOk`](https://agriculture.ld.admin.ch/eCH-0309/1/animalhistorystate/TemporaryOk) | Temporär OK | Die Tiergeschichte gilt vorläufig als korrekt |

</div>

## Zweck (Equiden)

Verwendungszweck eines Equiden; er bestimmt, ob der Equide zur
Lebensmittelgewinnung geschlachtet werden darf.

<div id="tbl-codelist-equidtypeofusage">

Tabelle 10: Werte der Codeliste Zweck (Equiden).

| Code | Name | Beschreibung |
|:---|:---|:---|
| [`CompanionAnimal`](https://agriculture.ld.admin.ch/eCH-0309/1/equidtypeofusage/CompanionAnimal) | Heimtier | Equide, der nicht zur Lebensmittelgewinnung geschlachtet werden darf |
| [`FarmAnimal`](https://agriculture.ld.admin.ch/eCH-0309/1/equidtypeofusage/FarmAnimal) | Nutztier | Equide, der zur Lebensmittelgewinnung geschlachtet werden darf |

</div>

## Zweck (Rinder, Schafe, Ziegen)

Nutzungsart von Rindern, Schafen und Ziegen.

<div id="tbl-codelist-animaltypeofuse">

Tabelle 11: Werte der Codeliste Zweck (Rinder, Schafe, Ziegen).

| Code | Name | Beschreibung |
|:---|:---|:---|
| [`Milk`](https://agriculture.ld.admin.ch/eCH-0309/1/animaltypeofuse/Milk) | Milch | Milchkühe, -schafe und -ziegen |
| [`Other`](https://agriculture.ld.admin.ch/eCH-0309/1/animaltypeofuse/Other) | Andere | Jede andere Nutzung als die Milchproduktion, z. B. Fleischproduktion |

</div>

# Sicherheitsaspekte

Informationen zu den ausdrücklich massgeblichen rechtlichen Grundlagen
oder ein Hinweis darauf, dass bei der Umsetzung die entsprechenden
rechtlichen Grundlagen zu beachten sind.

# Haftungsausschluss

eCH-Standards, die der Verein eCH dem Anwender kostenlos zur Verfügung
stellt oder die auf eCH verweisen, haben nur den Status von
Empfehlungen. Der Verein eCH haftet in keinem Fall für Entscheidungen
oder Massnahmen, die der Anwender auf der Grundlage dieser Dokumente
trifft bzw. ergreift. Der Anwender ist dafür verantwortlich, die
Dokumente vor ihrer Verwendung selbst zu überprüfen und gegebenenfalls
fachlichen Rat einzuholen. eCH-Standards können und sollen die
technische, organisatorische oder rechtliche Beratung im Einzelfall
nicht ersetzen.

Dokumente, Verfahren, Methoden, Produkte und Standards, auf die in
eCH-Standards verwiesen wird, sind möglicherweise durch Marken-,
Urheber- oder Patentrechte geschützt. Es liegt in der ausschliesslichen
Verantwortung des Anwenders, die erforderlichen Lizenzen von den
berechtigten Personen und/oder Organisationen einzuholen.

Obwohl der Verein eCH bei der Erstellung der eCH-Standards mit
angemessener Sorgfalt vorgegangen ist, kann er keine Gewährleistung oder
Garantie dafür übernehmen, dass die bereitgestellten Informationen und
Dokumente aktuell, vollständig, richtig oder fehlerfrei sind. eCH behält
sich das Recht vor, die Inhalte der eCH-Standards jederzeit und ohne
vorherige Ankündigung zu ändern.

Jede Haftung für Schäden, die durch die Nutzung der eCH-Standards durch
den Anwender entstehen, wird im gesetzlich zulässigen Rahmen
ausgeschlossen.

# Urheberrechte

Personen, die eCH-Standards erarbeiten, bleiben Inhaber ihrer geistigen
Eigentumsrechte. Diese Personen verpflichten sich jedoch, ihre geistigen
Eigentumsrechte oder andere Rechte an geistigen Eigentumsrechten
Dritter, soweit möglich, den jeweiligen Fachgruppen und dem Verein eCH
kostenlos und zur uneingeschränkten Nutzung und Weiterentwicklung im
Rahmen des Vereinszwecks zur Verfügung zu stellen.

Die von den Fachgruppen erarbeiteten Standards dürfen unter Nennung des
jeweiligen Autors von eCH kostenlos und in uneingeschränktem Umfang
genutzt, verbreitet und weiterentwickelt werden.

eCH-Standards sind vollständig dokumentiert und frei von lizenz-
und/oder patentrechtlichen Einschränkungen. Die dazugehörige
Dokumentation kann kostenlos angefordert werden. Diese Bestimmungen
gelten jedoch nur für die von eCH erarbeiteten Standards, nicht aber für
Standards oder Produkte Dritter, die auf eCH-Standards verweisen. Die
Standards enthalten die entsprechenden Hinweise auf Rechte Dritter.

# Anhang A - Referenzen

<div id="refs" class="references csl-bib-body">

<div id="ref-blw-agate" class="csl-entry">

<span class="csl-left-margin">\[Agate\]
</span><span class="csl-right-inline">Bundesamt für Landwirtschaft
(BLW): *agate.ch – der Online-Schalter für die Landwirtschaft*. URL
<https://www.blw.admin.ch/blw/de/home/politik/datenmanagement/agate.html>. -
abgerufen am 2026-10-30</span>

</div>

<div id="ref-blw-agrarumweltmonitoring" class="csl-entry">

<span class="csl-left-margin">\[Agrarumweltmonitoring\]
</span><span class="csl-right-inline">Bundesamt für Landwirtschaft
(BLW): *Agrarumweltmonitoring*. URL
<https://www.blw.admin.ch/de/agrarumweltmonitoring>. - abgerufen am
2026-10-30</span>

</div>

<div id="ref-sbv-agristat" class="csl-entry">

<span class="csl-left-margin">\[Agristat\]
</span><span class="csl-right-inline">Schweizer Bauernverband (SBV):
*Agristat – Statistik der Schweizer Landwirtschaft*. URL
<https://www.sbv-usp.ch/de/services/agristat-statistik-der-schweizer-landwirtschaft>. -
abgerufen am 2026-10-30</span>

</div>

<div id="ref-animaltracing-openapi" class="csl-entry">

<span class="csl-left-margin">\[AnimalTracing openAPI\]
</span><span class="csl-right-inline">Identitas AG: *TVD API Gateway
Animal Tracing*. URL
<https://test-01-tvd-api-at.identitas.ch/open-api/v1.0>. - abgerufen am
2026-11-04</span>

</div>

<div id="ref-bundesrat2015bse" class="csl-entry">

<span class="csl-left-margin">\[Bundesrat 2015\]
</span><span class="csl-right-inline">Der Bundesrat: *Erfolg nach 25
Jahren BSE-Bekämpfung*. URL <https://www.admin.ch/de/nsb?id=57438>. -
abgerufen am 2026-10-30</span>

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
abgerufen am 2026-10-30. — EUR-Lex – Zusammenfassungen der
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
<https://www.identitas.ch/produkte/labelbase>. - abgerufen am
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
<https://www.proviande.ch/de/herkunft>. - abgerufen am 2026-10-30</span>

</div>

<div id="ref-bfs-stru" class="csl-entry">

<span class="csl-left-margin">\[STRU\]
</span><span class="csl-right-inline">Bundesamt für Statistik (BFS):
*Landwirtschaftliche Strukturerhebung*. URL
<https://www.bfs.admin.ch/bfs/de/home/statistiken/land-forstwirtschaft/erhebungen/stru.html>. -
abgerufen am 2026-10-30</span>

</div>

<div id="ref-identitas-tierstatistik" class="csl-entry">

<span class="csl-left-margin">\[Tierstatistik\]
</span><span class="csl-right-inline">Identitas AG: *Tierstatistik*. URL
<https://tierstatistik.identitas.ch>. - abgerufen am 2026-10-30</span>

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

# Anhang B - Mitwirkung und Prüfung

<div id="tbl-authors">

Tabelle 12: Autoren und Revision

| Name | Organisation |
|:---|:---|
| Jaquelino Barbosa | Qualitas AG |
| Florian Frauchiger | Geschäftsstelle IKT VSKT |
| Daniela Hadorn Schneider | Bundesamt für Lebensmittelsicherheit und Veterinärwesen |
| David Joller | Identitas AG |
| Christoph Keller | VSKT |
| Damian Oswald | Bundesamt für Landwirtschaft |
| Matthieu Perthuis | GS1 Switzerland |
| Sara Schärrer | Bundesamt für Lebensmittelsicherheit und Veterinärwesen |
| Domenic Schneider | GS1 Switzerland |
| Heinzpeter Schwermer | Bundesamt für Lebensmittelsicherheit und Veterinärwesen |
| Lea Stauber | Bundesamt für Landwirtschaft |
| Christian Wilda | Bundesamt für Landwirtschaft |

</div>

# Anhang C - Abkürzungen und Glossar

<div id="tbl-glossary">

Tabelle 13: Glossar des Hilfsmittels eCH-0309

<table>
<colgroup>
<col style="width: 35%" />
<col style="width: 65%" />
</colgroup>
<thead>
<tr>
<th style="text-align: left;">Begriff</th>
<th style="text-align: left;">Beschreibung</th>
</tr>
</thead>
<tbody>
<tr>
<td style="text-align: left;"><strong>Agrarpolitisches
Informationssystem</strong> (AGIS)</td>
<td style="text-align: left;">Informationssystem für Betriebs-,
Struktur- und Beitragsdaten (<a
href="https://www.blw.admin.ch/de/anwendung-agis">BLW</a>).</td>
</tr>
<tr>
<td style="text-align: left;"><strong>Application Programming
Interface</strong> (API)</td>
<td style="text-align: left;">Eine technische Schnittstelle, über die
Programme Daten mit einem anderen System austauschen, z.B. die
TVD-Schnittstelle AnimalTracing.</td>
</tr>
<tr>
<td style="text-align: left;"><strong>Betriebs- und
Unternehmensregister</strong> (BUR)</td>
<td style="text-align: left;">Das Betriebs- und Unternehmensregister
(BUR) umfasst alle in der Schweiz tätigen Unternehmen und Betriebe (<a
href="https://www.bfs.admin.ch/de/unternehmensregister-bur">bfs.admin.ch</a>).</td>
</tr>
<tr>
<td style="text-align: left;"><strong>Bewirtschafter</strong></td>
<td style="text-align: left;">Die natürliche oder juristische Person
oder die Personengesellschaft, die einen Betrieb auf eigene Rechnung und
Gefahr führt und damit das Geschäftsrisiko trägt (LBV Art. 2 Abs.
1).</td>
</tr>
<tr>
<td style="text-align: left;"><strong>Bovine spongiforme
Enzephalopathie</strong> (BSE)</td>
<td style="text-align: left;">Auszurottende Seuche (TSV Art. 3).</td>
</tr>
<tr>
<td style="text-align: left;"><strong>Bovine Virusdiarrhoe</strong>
(BVD)</td>
<td style="text-align: left;">Auszurottende Seuche (TSV Art. 3). Die TVD
übernimmt den BVD-Status der Tiere und Tierhaltungen aus dem
Informationssystem für Vollzugsdaten des öffentlichen Veterinärdienstes
(IdTVD-V Art. 12 Bst. b Ziff. 1).</td>
</tr>
<tr>
<td style="text-align: left;"><strong>Bundesamt für
Landwirtschaft</strong> (BLW)</td>
<td style="text-align: left;"></td>
</tr>
<tr>
<td style="text-align: left;"><strong>Bundesamt für Statistik</strong>
(BFS)</td>
<td style="text-align: left;"></td>
</tr>
<tr>
<td style="text-align: left;"><strong>Eidgenössischer
Gebäudeidentifikator</strong> (EGID)</td>
<td style="text-align: left;"></td>
</tr>
<tr>
<td style="text-align: left;"><strong>Grossvieheinheit</strong>
(GVE)</td>
<td style="text-align: left;">Einheit, in welche die
landwirtschaftlichen Nutztiere der verschiedenen Kategorien umgerechnet
werden; die Faktoren stehen im Anhang der LBV (LBV Art. 27 Abs. 1).</td>
</tr>
<tr>
<td style="text-align: left;"><strong>Internationalized Resource
Identifier</strong> (IRI)</td>
<td style="text-align: left;">Eine Unicode-Zeichenkette, die der in RFC
3987 definierten Syntax entspricht (<a
href="https://www.w3.org/TR/rdf11-concepts/">RDF 1.1 Concepts</a>).</td>
</tr>
<tr>
<td style="text-align: left;"><strong>Landwirtschaftliche
Begriffsverordnung</strong> (LBV)</td>
<td style="text-align: left;">Verordnung über landwirtschaftliche
Begriffe und die Anerkennung von Betriebsformen (<a
href="https://www.fedlex.admin.ch/eli/cc/1999/13/de">SR
910.91</a>).</td>
</tr>
<tr>
<td style="text-align: left;"><strong>Linked Data Service</strong>
(LINDAS)</td>
<td style="text-align: left;">Mit LINDAS können öffentliche Verwaltungen
ihre Daten in Form von Knowledge Graphs publizieren. LINDAS wird vom
Schweizerischen Bundesarchiv betrieben (<a
href="https://lindas.admin.ch/">lindas.admin.ch</a>).</td>
</tr>
<tr>
<td style="text-align: left;"><strong>Lumpy Skin Disease</strong>
(LSD)</td>
<td style="text-align: left;">Hochansteckende Seuche, in der TSV als
«Dermatitis nodularis (Lumpy skin disease)» aufgeführt (TSV Art.
2).</td>
</tr>
<tr>
<td style="text-align: left;"><strong>Meldende Person</strong></td>
<td style="text-align: left;">Die Person oder die Personen, die für eine
Tierhaltung oder für einen Equideneigentümer Meldungen machen.</td>
</tr>
<tr>
<td style="text-align: left;"><strong>Resource Description
Framework</strong> (RDF)</td>
<td style="text-align: left;">Ein Framework zur Darstellung von
Informationen im Web (<a
href="https://www.w3.org/TR/rdf11-concepts/">RDF 1.1 Concepts</a>).</td>
</tr>
<tr>
<td style="text-align: left;"><strong>Stammbetrieb</strong></td>
<td style="text-align: left;">Bei Rindern kann ein Stammbetrieb
hinterlegt werden, um die Zugehörigkeit der Tiere zu einer Tierhaltung
abzubilden, wenn sich ein Tier auf einer anderen örtlichen Einheit
befindet.</td>
</tr>
<tr>
<td style="text-align: left;"><strong>Tierhaltung</strong></td>
<td style="text-align: left;">Tierhaltung nach TSV Art. 6 Bst. o:
landwirtschaftliche Tierhaltungen nach LBV Art. 11, Wanderherden,
Viehhandelsunternehmen mit Stallungen und Einrichtungen zum Halten von
Tieren, Tierkliniken, Schlachtbetriebe, Viehmärkte, Viehauktionen,
Viehausstellungen und ähnliche Veranstaltungen, nichtkommerzielle
Tierhaltungen, Aquakulturbetriebe (IdTVD-V Art. 2 Bst. b).</td>
</tr>
<tr>
<td style="text-align: left;"><strong>Tierseuchenverordnung</strong>
(TSV)</td>
<td style="text-align: left;"><a
href="https://www.fedlex.admin.ch/eli/cc/1995/3716_3716_3716/de">SR
916.401</a></td>
</tr>
<tr>
<td style="text-align: left;"><strong>Tierverkehrsdatenbank</strong>
(TVD)</td>
<td style="text-align: left;">Die Tierverkehrsdatenbank (TVD) bildet die
Grundlage für die Rückverfolgbarkeit der darin registrierten Tiere (<a
href="https://www.identitas.ch/produkte/tvd">identitas.ch</a>).</td>
</tr>
<tr>
<td style="text-align: left;"><strong>Tripel</strong></td>
<td style="text-align: left;"><p>Ein RDF-Tripel besteht aus drei
Komponenten: dem Subjekt, dem Prädikat und dem Objekt (<a
href="https://www.w3.org/TR/rdf11-concepts/">RDF 1.1 Concepts</a>).</p>
<p><em>Oberbegriff</em>: Resource Description Framework</p></td>
</tr>
<tr>
<td style="text-align: left;"><strong>Unified Modeling Language</strong>
(UML)</td>
<td style="text-align: left;">Eine standardisierte grafische Sprache zur
Darstellung von Datenmodellen und Software, z.B. in
Klassendiagrammen.</td>
</tr>
<tr>
<td style="text-align: left;"><strong>Universal Equine Life
Number</strong> (UELN)</td>
<td style="text-align: left;">Identifikationsnummer eines Equiden
(IdTVD-V Art. 2 Bst. c Ziff. 2).</td>
</tr>
<tr>
<td
style="text-align: left;"><strong>Unternehmens-Identifikationsnummer</strong>
(UID)</td>
<td style="text-align: left;">Die Unternehmens-Identifikationsnummer
(UID) kennzeichnet jedes in der Schweiz tätige Unternehmen (<a
href="https://www.bfs.admin.ch/de/unternehmensidentifikation-uid">bfs.admin.ch</a>).</td>
</tr>
<tr>
<td style="text-align: left;"><strong>Verordnung über die Identitas AG
und die Tierverkehrsdatenbank</strong> (IdTVD-V)</td>
<td style="text-align: left;"><a
href="https://www.fedlex.admin.ch/eli/cc/2021/751/de">SR
916.404.1</a></td>
</tr>
<tr>
<td style="text-align: left;"><strong>Verordnung über tierische
Nebenprodukte</strong> (VTNP)</td>
<td style="text-align: left;">Verordnung über tierische Nebenprodukte
(<a href="https://www.fedlex.admin.ch/eli/cc/2011/372/de">SR
916.441.22</a>).</td>
</tr>
</tbody>
</table>

</div>

# Anhang D - Abbildung auf die TVD-Schnittstelle

<a href="#tbl-animaltracing-attributes"
class="quarto-xref">Tabelle 14</a> zeigt für jede Klasse und jedes
Attribut des Datenmodells das entsprechende Feld der
openAPI-Schnittstelle AnimalTracing \[AnimalTracing openAPI\]. Bei einer
Klasse ist das Schema der Schnittstelle angegeben, bei einem Attribut
das Feld in der Form `Schema.Feld`. Steht bei einem Attribut nur der
Name einer Enumeration, etwa `EnumGenus`, stammen seine Werte aus dieser
Enumeration. Unterscheiden sich die Felder je nach Nutztierart, sind
alle aufgeführt. Ein Strich bedeutet, dass die openAPI-Schnittstelle
kein entsprechendes Feld enthält. Das betrifft die Gruppenmeldungen für
Schweine und Geflügel sowie die Meldungen zu Equiden. Diese sind nur im
Webservice AnimalTracing beschrieben (technische Servicebeschreibung
v1.32.1).

<div id="tbl-animaltracing-attributes">

Tabelle 14: Felder der TVD-Schnittstelle, denen die Klassen und
Attribute des Datenmodells entsprechen.

<table>
<colgroup>
<col style="width: 20%" />
<col style="width: 30%" />
<col style="width: 50%" />
</colgroup>
<thead>
<tr>
<th style="text-align: left;">Klasse</th>
<th style="text-align: left;">Attribut</th>
<th style="text-align: left;">Feld der TVD-Schnittstelle</th>
</tr>
</thead>
<tbody>
<tr>
<td style="text-align: left;"><a
href="#sec-nodeshape-legalunit">Rechtliche Einheit</a></td>
<td style="text-align: left;">(Klasse)</td>
<td
style="text-align: left;"><code>LegalUnitOrganisationResponse</code><br />
<code>LegalUnitPersonResponse</code></td>
</tr>
<tr>
<td style="text-align: left;"><a
href="#sec-nodeshape-animalkeeper">Tierhaltender</a></td>
<td style="text-align: left;">(Klasse)</td>
<td style="text-align: left;"><code>FarmManagerV1Response</code><br />
<code>LegalUnitOrganisationResponse</code><br />
<code>LegalUnitPersonResponse</code></td>
</tr>
<tr>
<td style="text-align: left;"><a
href="#sec-nodeshape-localunit">Örtliche Einheit</a></td>
<td style="text-align: left;">(Klasse)</td>
<td style="text-align: left;"><code>FarmDataV1Response</code><br />
<code>LocalUnitOwnResponse</code><br />
<code>LocalUnitPublicResponse</code></td>
</tr>
<tr>
<td style="text-align: left;"></td>
<td style="text-align: left;">Tierhaltender (<a
href="https://agriculture.ld.admin.ch/eCH-0309/1/animalKeeper">:animalKeeper</a>)</td>
<td
style="text-align: left;"><code>LocalUnitOwnResponse.mainUid</code></td>
</tr>
<tr>
<td style="text-align: left;"></td>
<td style="text-align: left;">TVD-Nummer (<a
href="https://agriculture.ld.admin.ch/eCH-0309/1/tvdNumber">:tvdNumber</a>)</td>
<td
style="text-align: left;"><code>FarmDataV1Response.atdNumber</code><br />
<code>LocalUnitOwnResponse.atdNumber</code></td>
</tr>
<tr>
<td style="text-align: left;"></td>
<td style="text-align: left;">Betriebsform (<a
href="https://agriculture.ld.admin.ch/eCH-0309/1/farmType">:farmType</a>)</td>
<td
style="text-align: left;"><code>FarmDataV1Response.farmType</code><br />
<code>LocalUnitResponse.farmType</code></td>
</tr>
<tr>
<td style="text-align: left;"></td>
<td style="text-align: left;">BVD-Status (<a
href="https://agriculture.ld.admin.ch/eCH-0309/1/bvdState">:bvdState</a>)</td>
<td style="text-align: left;"><code>BvdState</code></td>
</tr>
<tr>
<td style="text-align: left;"></td>
<td style="text-align: left;">Moderhinkestatus (<a
href="https://agriculture.ld.admin.ch/eCH-0309/1/footRotState">:footRotState</a>)</td>
<td style="text-align: left;"><code>FootRotState</code></td>
</tr>
<tr>
<td style="text-align: left;"><a
href="#sec-nodeshape-animal">Einzeltier</a></td>
<td style="text-align: left;">(Klasse)</td>
<td style="text-align: left;"><code>CattleDetailV1Response</code><br />
<code>EquidDetailsV1EquidResponse</code><br />
<code>GoatDetailV1Response</code><br />
<code>SheepDetailV1Response</code></td>
</tr>
<tr>
<td style="text-align: left;"></td>
<td style="text-align: left;">Identifikation Mutter (<a
href="https://agriculture.ld.admin.ch/eCH-0309/1/mother">:mother</a>)</td>
<td
style="text-align: left;"><code>CattleDetailV1ParentageResponse.motherEartagNumber</code><br />
<code>EquidDetailsParentageResponse.motherUeln</code><br />
<code>GoatDetailV1ParentageResponse.motherEartagNumber</code><br />
<code>SheepDetailV1ParentageResponse.motherEartagNumber</code></td>
</tr>
<tr>
<td style="text-align: left;"></td>
<td style="text-align: left;">Aktueller Standort (<a
href="https://agriculture.ld.admin.ch/eCH-0309/1/currentLocalUnit">:currentLocalUnit</a>)</td>
<td
style="text-align: left;"><code>CattleDetailV1LocationResponse.currentLocalUnitLocalId</code><br />
<code>EquidOwnershipListV1EquidResponse.currentFarm</code><br />
<code>GoatDetailV1LocationResponse.currentLocalUnitLocalId</code><br />
<code>SheepDetailV1LocationResponse.currentLocalUnitLocalId</code></td>
</tr>
<tr>
<td style="text-align: left;"></td>
<td style="text-align: left;">Identifikator (<a
href="https://agriculture.ld.admin.ch/eCH-0309/1/identifier">:identifier</a>)</td>
<td
style="text-align: left;"><code>CattleDetailV1Response.eartagNumber</code><br />
<code>EquidDetailsV1EquidResponse.ueln</code><br />
<code>GoatDetailV1Response.eartagNumber</code><br />
<code>SheepDetailV1Response.eartagNumber</code></td>
</tr>
<tr>
<td style="text-align: left;"></td>
<td style="text-align: left;">Nutztierart (<a
href="https://agriculture.ld.admin.ch/eCH-0309/1/genus">:genus</a>)</td>
<td style="text-align: left;"><code>EnumGenus</code></td>
</tr>
<tr>
<td style="text-align: left;"></td>
<td style="text-align: left;">Geschlecht (<a
href="https://agriculture.ld.admin.ch/eCH-0309/1/gender">:gender</a>)</td>
<td style="text-align: left;"><code>EnumGender</code></td>
</tr>
<tr>
<td style="text-align: left;"></td>
<td style="text-align: left;">Geburtsdatum (<a
href="https://agriculture.ld.admin.ch/eCH-0309/1/dateOfBirth">:dateOfBirth</a>)</td>
<td
style="text-align: left;"><code>CattleDetailV1Response.dateOfBirth</code><br />
<code>EquidDetailsV1EquidResponse.dateOfBirth</code><br />
<code>GoatDetailV1Response.dateOfBirth</code><br />
<code>SheepDetailV1Response.dateOfBirth</code></td>
</tr>
<tr>
<td style="text-align: left;"></td>
<td style="text-align: left;">Todesdatum (<a
href="https://agriculture.ld.admin.ch/eCH-0309/1/dateOfDeath">:dateOfDeath</a>)</td>
<td
style="text-align: left;"><code>CattleDetailV1Response.dateOfDeath</code><br />
<code>EquidDetailsV1EquidResponse.dateOfDeath</code><br />
<code>GoatDetailV1Response.dateOfDeath</code><br />
<code>SheepDetailV1Response.dateOfDeath</code></td>
</tr>
<tr>
<td style="text-align: left;"></td>
<td style="text-align: left;">Kastriert (<a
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
<td style="text-align: left;">Rasse (<a
href="https://agriculture.ld.admin.ch/eCH-0309/1/breed">:breed</a>)</td>
<td
style="text-align: left;"><code>CattleDetailV1Response.breed</code><br />
<code>EquidDetailsV1EquidResponse.breed</code><br />
<code>GoatDetailV1Response.breed</code><br />
<code>SheepDetailV1Response.breed</code></td>
</tr>
<tr>
<td style="text-align: left;"><a
href="#sec-nodeshape-ruminant">Wiederkäuer</a></td>
<td style="text-align: left;">(Klasse)</td>
<td style="text-align: left;"><code>CattleDetailV1Response</code><br />
<code>GoatDetailV1Response</code><br />
<code>SheepDetailV1Response</code></td>
</tr>
<tr>
<td style="text-align: left;"></td>
<td style="text-align: left;">Identifikation Vater (<a
href="https://agriculture.ld.admin.ch/eCH-0309/1/father">:father</a>)</td>
<td
style="text-align: left;"><code>CattleDetailV1ParentageResponse.fatherEartagNumber</code><br />
<code>GoatDetailV1ParentageResponse.fatherEartagNumber</code><br />
<code>SheepDetailV1ParentageResponse.fatherEartagNumber</code></td>
</tr>
<tr>
<td style="text-align: left;"></td>
<td style="text-align: left;">Nutztierart (<a
href="https://agriculture.ld.admin.ch/eCH-0309/1/genus">:genus</a>)</td>
<td style="text-align: left;"><code>EnumGenus</code></td>
</tr>
<tr>
<td style="text-align: left;"></td>
<td style="text-align: left;">Tiergeschichtestatus (<a
href="https://agriculture.ld.admin.ch/eCH-0309/1/historyState">:historyState</a>)</td>
<td style="text-align: left;"><code>EnumAnimalHistoryState</code></td>
</tr>
<tr>
<td style="text-align: left;"></td>
<td style="text-align: left;">Zweck (<a
href="https://agriculture.ld.admin.ch/eCH-0309/1/typeOfUse">:typeOfUse</a>)</td>
<td style="text-align: left;"><code>EnumAnimalTypeOfUse</code></td>
</tr>
<tr>
<td style="text-align: left;"></td>
<td style="text-align: left;">LSD-Impfstatus (<a
href="https://agriculture.ld.admin.ch/eCH-0309/1/lsdVaccinationState">:lsdVaccinationState</a>)</td>
<td style="text-align: left;"><code>EnumCattleLsdState</code></td>
</tr>
<tr>
<td style="text-align: left;"></td>
<td style="text-align: left;">LSD-Impfdatum (<a
href="https://agriculture.ld.admin.ch/eCH-0309/1/lsdVaccinationDate">:lsdVaccinationDate</a>)</td>
<td
style="text-align: left;"><code>CattleDetailV1DiseasesResponse.lsdVaccinationDate</code></td>
</tr>
<tr>
<td style="text-align: left;"><a
href="#sec-nodeshape-equid">Equide</a></td>
<td style="text-align: left;">(Klasse)</td>
<td
style="text-align: left;"><code>EquidDetailsEquidResponse</code><br />
<code>EquidDetailsPublicEquidResponse</code></td>
</tr>
<tr>
<td style="text-align: left;"></td>
<td style="text-align: left;">Eigentümer oder Eigentümerin (<a
href="https://agriculture.ld.admin.ch/eCH-0309/1/owner">:owner</a>)</td>
<td
style="text-align: left;"><code>EquidDetailsOwnerResponse.uid</code><br />
<code>EquidOwnershipListV1LegalUnitResponse.uid</code></td>
</tr>
<tr>
<td style="text-align: left;"></td>
<td style="text-align: left;">Identifikation genetische Mutter (<a
href="https://agriculture.ld.admin.ch/eCH-0309/1/geneticMother">:geneticMother</a>)</td>
<td
style="text-align: left;"><code>EquidDetailsParentageResponse.geneticMotherUeln</code></td>
</tr>
<tr>
<td style="text-align: left;"></td>
<td style="text-align: left;">Nutztierart (<a
href="https://agriculture.ld.admin.ch/eCH-0309/1/genus">:genus</a>)</td>
<td style="text-align: left;"><code>EnumGenus</code></td>
</tr>
<tr>
<td style="text-align: left;"></td>
<td style="text-align: left;">Grössenkategorie (<a
href="https://agriculture.ld.admin.ch/eCH-0309/1/withersClass">:withersClass</a>)</td>
<td style="text-align: left;"><code>EnumEquidWithersClass</code></td>
</tr>
<tr>
<td style="text-align: left;"></td>
<td style="text-align: left;">Meldestatus (<a
href="https://agriculture.ld.admin.ch/eCH-0309/1/notificationState">:notificationState</a>)</td>
<td
style="text-align: left;"><code>EnumEquidNotificationState</code></td>
</tr>
<tr>
<td style="text-align: left;"></td>
<td style="text-align: left;">Zweck (<a
href="https://agriculture.ld.admin.ch/eCH-0309/1/typeOfEquidUsage">:typeOfEquidUsage</a>)</td>
<td style="text-align: left;"><code>EquidTypeOfUsage</code></td>
</tr>
<tr>
<td style="text-align: left;"></td>
<td style="text-align: left;">Equidenart (<a
href="https://agriculture.ld.admin.ch/eCH-0309/1/species">:species</a>)</td>
<td style="text-align: left;"><code>EquidSpecies</code></td>
</tr>
<tr>
<td style="text-align: left;"></td>
<td style="text-align: left;">Mikrochipnummer (<a
href="https://agriculture.ld.admin.ch/eCH-0309/1/microchipNumber">:microchipNumber</a>)</td>
<td
style="text-align: left;"><code>EquidDetailsV1EquidResponse.microchipNumber</code></td>
</tr>
<tr>
<td style="text-align: left;"></td>
<td style="text-align: left;">Geburtsort (<a
href="https://agriculture.ld.admin.ch/eCH-0309/1/placeOfBirth">:placeOfBirth</a>)</td>
<td
style="text-align: left;"><code>EquidDetailsV1EquidResponse.placeOfBirth</code></td>
</tr>
<tr>
<td style="text-align: left;"><a
href="#sec-nodeshape-animalnotification">Meldung Einzeltier</a></td>
<td style="text-align: left;">(Klasse)</td>
<td
style="text-align: left;"><code>CattleDetailV1NotificationResponse</code><br />
<code>GoatDetailV1NotificationResponse</code><br />
<code>SheepDetailV1NotificationResponse</code></td>
</tr>
<tr>
<td style="text-align: left;"></td>
<td style="text-align: left;">Einzeltier (<a
href="https://agriculture.ld.admin.ch/eCH-0309/1/animal">:animal</a>)</td>
<td
style="text-align: left;"><code>CattleDetailV1Response.eartagNumber</code><br />
<code>GoatDetailV1Response.eartagNumber</code><br />
<code>SheepDetailV1Response.eartagNumber</code></td>
</tr>
<tr>
<td style="text-align: left;"></td>
<td style="text-align: left;">Örtliche Einheit (<a
href="https://agriculture.ld.admin.ch/eCH-0309/1/localUnit">:localUnit</a>)</td>
<td
style="text-align: left;"><code>CattleDetailV1NotificationResponse.localId</code><br />
<code>GoatDetailV1NotificationResponse.localId</code><br />
<code>SheepDetailV1NotificationResponse.localId</code></td>
</tr>
<tr>
<td style="text-align: left;"></td>
<td style="text-align: left;">Herkunft (<a
href="https://agriculture.ld.admin.ch/eCH-0309/1/originLocalUnit">:originLocalUnit</a>)</td>
<td
style="text-align: left;"><code>ArrivalNotificationResponse.originLocalId</code></td>
</tr>
<tr>
<td style="text-align: left;"></td>
<td style="text-align: left;">Eigentümer oder Eigentümerin (<a
href="https://agriculture.ld.admin.ch/eCH-0309/1/owner">:owner</a>)</td>
<td style="text-align: left;">–</td>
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
<td style="text-align: left;">Nutztierart (<a
href="https://agriculture.ld.admin.ch/eCH-0309/1/genus">:genus</a>)</td>
<td style="text-align: left;"><code>EnumGenus</code></td>
</tr>
<tr>
<td style="text-align: left;"></td>
<td style="text-align: left;">Meldungstyp (<a
href="https://agriculture.ld.admin.ch/eCH-0309/1/notificationType">:notificationType</a>)</td>
<td
style="text-align: left;"><code>CattleDetailV1NotificationResponse.notificationType</code><br />
<code>GoatDetailV1NotificationResponse.notificationType</code><br />
<code>SheepDetailV1NotificationResponse.notificationType</code></td>
</tr>
<tr>
<td style="text-align: left;"></td>
<td style="text-align: left;">Ereignisdatum (<a
href="https://agriculture.ld.admin.ch/eCH-0309/1/eventDate">:eventDate</a>)</td>
<td
style="text-align: left;"><code>CattleDetailV1NotificationResponse.eventDate</code><br />
<code>GoatDetailV1NotificationResponse.eventDate</code><br />
<code>SheepDetailV1NotificationResponse.eventDate</code></td>
</tr>
<tr>
<td style="text-align: left;"></td>
<td style="text-align: left;">Meldedatum (<a
href="https://agriculture.ld.admin.ch/eCH-0309/1/notificationDate">:notificationDate</a>)</td>
<td
style="text-align: left;"><code>CattleDetailV1NotificationResponse.notificationDateTime</code><br />
<code>GoatDetailV1NotificationResponse.notificationDateTime</code><br />
<code>SheepDetailV1NotificationResponse.notificationDateTime</code></td>
</tr>
<tr>
<td style="text-align: left;"><a
href="#sec-nodeshape-groupnotification">Gruppenmeldung</a></td>
<td style="text-align: left;">(Klasse)</td>
<td style="text-align: left;">–</td>
</tr>
<tr>
<td style="text-align: left;"><a
href="#sec-nodeshape-stay">Aufenthalt</a></td>
<td style="text-align: left;">(Klasse)</td>
<td
style="text-align: left;"><code>CattleDetailV1StaysResponse</code><br />
<code>EquidDetailsV1FarmHistoryResponse</code><br />
<code>GoatDetailV1StaysResponse</code><br />
<code>SheepDetailV1StaysResponse</code></td>
</tr>
<tr>
<td style="text-align: left;"></td>
<td style="text-align: left;">Einzeltier (<a
href="https://agriculture.ld.admin.ch/eCH-0309/1/animal">:animal</a>)</td>
<td
style="text-align: left;"><code>CattleDetailV1Response.eartagNumber</code><br />
<code>EquidDetailsV1EquidResponse.ueln</code><br />
<code>GoatDetailV1Response.eartagNumber</code><br />
<code>SheepDetailV1Response.eartagNumber</code></td>
</tr>
<tr>
<td style="text-align: left;"></td>
<td style="text-align: left;">Örtliche Einheit (<a
href="https://agriculture.ld.admin.ch/eCH-0309/1/localUnit">:localUnit</a>)</td>
<td
style="text-align: left;"><code>CattleDetailV1StaysResponse.stayLocalUnit</code><br />
<code>EquidDetailsV1FarmHistoryResponse.localId</code><br />
<code>GoatDetailV1StaysResponse.stayLocalUnit</code><br />
<code>SheepDetailV1StaysResponse.stayLocalUnit</code></td>
</tr>
<tr>
<td style="text-align: left;"></td>
<td style="text-align: left;">Zugangsdatum (<a
href="https://agriculture.ld.admin.ch/eCH-0309/1/dateOfArrival">:dateOfArrival</a>)</td>
<td
style="text-align: left;"><code>CattleDetailV1StaysResponse.arrival</code><br />
<code>EquidDetailsV1FarmHistoryResponse.dateOfArrival</code><br />
<code>GoatDetailV1StaysResponse.arrival</code><br />
<code>SheepDetailV1StaysResponse.arrival</code></td>
</tr>
<tr>
<td style="text-align: left;"></td>
<td style="text-align: left;">Abgangsdatum (<a
href="https://agriculture.ld.admin.ch/eCH-0309/1/dateOfLeaving">:dateOfLeaving</a>)</td>
<td
style="text-align: left;"><code>CattleDetailV1StaysResponse.leaving</code><br />
<code>EquidDetailsV1FarmHistoryResponse.dateOfLeaving</code><br />
<code>GoatDetailV1StaysResponse.leaving</code><br />
<code>SheepDetailV1StaysResponse.leaving</code></td>
</tr>
<tr>
<td style="text-align: left;"></td>
<td style="text-align: left;">Im Ausland (<a
href="https://agriculture.ld.admin.ch/eCH-0309/1/abroad">:abroad</a>)</td>
<td
style="text-align: left;"><code>EquidDetailsV1FarmHistoryResponse.isAbroad</code></td>
</tr>
</tbody>
</table>

</div>

Bei den Wertebereichen in
<a href="#tbl-animaltracing-enums" class="quarto-xref">Tabelle 15</a>
ist der Code eines Werts das gleichnamige Element einer Enumeration der
TVD-Schnittstelle AnimalTracing.

Beim Bewegungstyp führt die Schnittstelle die Bewegungstypen je
Nutztierart in eigenen Enumerationen, teils unter anderem Namen. Die
folgende Tabelle zeigt, welche Elemente der Schnittstelle einem Wert
entsprechen; Werte ohne Entsprechung in der Schnittstelle sind nicht
aufgeführt.

<div id="tbl-animaltracing-enums">

Tabelle 15: Enumerationen der TVD-Schnittstelle, aus denen die
Wertebereiche ihre Codes beziehen.

| Wertebereich | Enumeration der Schnittstelle |
|:---|:---|
| [Equidenart](#sec-codelist-equidspecies) | `EquidSpecies` |
| [Geschlecht](#sec-codelist-gender) | `EnumGender` |
| [Grössenkategorie](#sec-codelist-equidwithersclass) | `EnumEquidWithersClass` |
| [Meldestatus Equide](#sec-codelist-equidnotificationstate) | `EnumEquidNotificationState` |
| [Nutztierart](#sec-codelist-genus) | `EnumGenus` |
| [Tiergeschichtestatus](#sec-codelist-animalhistorystate) | `EnumAnimalHistoryState` |
| [Zweck (Equiden)](#sec-codelist-equidtypeofusage) | `EquidTypeOfUsage` |
| [Zweck (Rinder, Schafe, Ziegen)](#sec-codelist-animaltypeofuse) | `EnumAnimalTypeOfUse` |

</div>

<div id="tbl-animaltracing-codelist-notificationtype">

Tabelle 16: Entsprechungen der Werte des Wertebereichs Bewegungstyp in
der TVD-Schnittstelle.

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
<th style="text-align: left;">TVD-Schnittstelle</th>
</tr>
</thead>
<tbody>
<tr>
<td style="text-align: left;"><a
href="https://agriculture.ld.admin.ch/eCH-0309/1/notificationtype/Arrival"><code>Arrival</code></a></td>
<td style="text-align: left;">Zugang</td>
<td
style="text-align: left;"><code>EnumCattleNotificationType.Arrival</code><br />
<code>EnumGoatNotificationType.Arrival</code><br />
<code>EnumSheepNotificationType.Arrival</code></td>
</tr>
<tr>
<td style="text-align: left;"><a
href="https://agriculture.ld.admin.ch/eCH-0309/1/notificationtype/Birth"><code>Birth</code></a></td>
<td style="text-align: left;">Geburt</td>
<td
style="text-align: left;"><code>EnumCattleNotificationType.Birth</code><br />
<code>EnumGoatNotificationType.Birth</code><br />
<code>EnumSheepNotificationType.Birth</code></td>
</tr>
<tr>
<td style="text-align: left;"><a
href="https://agriculture.ld.admin.ch/eCH-0309/1/notificationtype/DeathBirth"><code>DeathBirth</code></a></td>
<td style="text-align: left;">Totgeburt</td>
<td
style="text-align: left;"><code>EnumCattleNotificationType.DeathBirth</code><br />
<code>EnumGoatNotificationType.DeathBirth</code><br />
<code>EnumSheepNotificationType.DeathBirth</code></td>
</tr>
<tr>
<td style="text-align: left;"><a
href="https://agriculture.ld.admin.ch/eCH-0309/1/notificationtype/Deceased"><code>Deceased</code></a></td>
<td style="text-align: left;">Verendung</td>
<td
style="text-align: left;"><code>EnumCattleNotificationType.Deceased</code><br />
<code>EnumGoatNotificationType.Deceased</code><br />
<code>EnumSheepNotificationType.Deceased</code></td>
</tr>
<tr>
<td style="text-align: left;"><a
href="https://agriculture.ld.admin.ch/eCH-0309/1/notificationtype/Export"><code>Export</code></a></td>
<td style="text-align: left;">Ausfuhr</td>
<td
style="text-align: left;"><code>EnumCattleNotificationType.Export</code><br />
<code>EnumGoatNotificationType.Export</code><br />
<code>EnumSheepNotificationType.Export</code></td>
</tr>
<tr>
<td style="text-align: left;"><a
href="https://agriculture.ld.admin.ch/eCH-0309/1/notificationtype/FirstRegistration"><code>FirstRegistration</code></a></td>
<td style="text-align: left;">Erstregistrierung</td>
<td
style="text-align: left;"><code>EnumGoatNotificationType.FirstRegistration</code><br />
<code>EnumSheepNotificationType.FirstRegistration</code></td>
</tr>
<tr>
<td style="text-align: left;"><a
href="https://agriculture.ld.admin.ch/eCH-0309/1/notificationtype/Import"><code>Import</code></a></td>
<td style="text-align: left;">Einfuhr</td>
<td
style="text-align: left;"><code>EnumCattleNotificationType.Import</code><br />
<code>EnumGoatNotificationType.Import</code><br />
<code>EnumSheepNotificationType.Import</code></td>
</tr>
<tr>
<td style="text-align: left;"><a
href="https://agriculture.ld.admin.ch/eCH-0309/1/notificationtype/Leaving"><code>Leaving</code></a></td>
<td style="text-align: left;">Abgang</td>
<td
style="text-align: left;"><code>EnumCattleNotificationType.Leaving</code><br />
<code>EnumGoatNotificationType.Leaving</code><br />
<code>EnumSheepNotificationType.Leaving</code></td>
</tr>
<tr>
<td style="text-align: left;"><a
href="https://agriculture.ld.admin.ch/eCH-0309/1/notificationtype/OnFarmSlaughter"><code>OnFarmSlaughter</code></a></td>
<td style="text-align: left;">Hofschlachtung</td>
<td
style="text-align: left;"><code>EnumCattleNotificationType.YardSlaughter</code><br />
<code>EnumGoatNotificationType.OnFarmSlaughter</code><br />
<code>EnumSheepNotificationType.OnFarmSlaughter</code></td>
</tr>
<tr>
<td style="text-align: left;"><a
href="https://agriculture.ld.admin.ch/eCH-0309/1/notificationtype/Slaughter"><code>Slaughter</code></a></td>
<td style="text-align: left;">Schlachtung</td>
<td
style="text-align: left;"><code>EnumCattleNotificationType.Slaughtering</code><br />
<code>EnumGoatNotificationType.Slaughter</code><br />
<code>EnumSheepNotificationType.Slaughter</code></td>
</tr>
</tbody>
</table>

</div>

# Anhang E - Änderungen gegenüber der Vorversion

Die Version 1.0.0 ist die erste Version dieses Hilfsmittels. Es gibt
daher keine Vorversion und keine Änderungen gegenüber einer solchen.
Künftige Änderungen je Version werden in den [Releases auf
GitHub](https://github.com/blw-ofag-ufag/eCH-0309/releases)
festgehalten.

# Anhang F - Abbildungsverzeichnis

# Anhang G - Tabellenverzeichnis
