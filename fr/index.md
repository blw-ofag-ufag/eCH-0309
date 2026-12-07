# Données sur le trafic des animaux

7 décembre 2026

- [Remarque](#sec-note)
- [<span class="toc-section-number">1</span>
  Introduction](#sec-introduction)
  - [<span class="toc-section-number">1.1</span> Statut](#sec-status)
  - [<span class="toc-section-number">1.2</span> Domaine
    d’application](#sec-scope-of-application)
  - [<span class="toc-section-number">1.3</span> La notification du
    trafic des animaux en Suisse](#sec-animal-movement-reporting)
  - [<span class="toc-section-number">1.4</span>
    Renvois](#sec-references)
- [<span class="toc-section-number">2</span> Noms abrégés et espaces de
  noms](#sec-namespaces)
- [<span class="toc-section-number">3</span> Modèle de
  données](#sec-data-model)
  - [<span class="toc-section-number">3.1</span> Unité
    juridique](#sec-nodeshape-legalunit)
  - [<span class="toc-section-number">3.2</span> Détenteur
    d’animaux](#sec-nodeshape-animalkeeper)
  - [<span class="toc-section-number">3.3</span> Unité
    locale](#sec-nodeshape-localunit)
  - [<span class="toc-section-number">3.4</span> Animal
    individuel](#sec-nodeshape-animal)
  - [<span class="toc-section-number">3.5</span>
    Ruminant](#sec-nodeshape-ruminant)
  - [<span class="toc-section-number">3.6</span>
    Équidé](#sec-nodeshape-equid)
  - [<span class="toc-section-number">3.7</span> Notification d’animal
    individuel](#sec-nodeshape-animalnotification)
  - [<span class="toc-section-number">3.8</span> Notification de
    groupe](#sec-nodeshape-groupnotification)
  - [<span class="toc-section-number">3.9</span>
    Séjour](#sec-nodeshape-stay)
- [<span class="toc-section-number">4</span> Domaines de
  valeurs](#sec-code-lists)
  - [<span class="toc-section-number">4.1</span> Catégorie de
    taille](#sec-codelist-equidwithersclass)
  - [<span class="toc-section-number">4.2</span> Espèce d’animal de
    rente](#sec-codelist-genus)
  - [<span class="toc-section-number">4.3</span> Espèce
    d’équidé](#sec-codelist-equidspecies)
  - [<span class="toc-section-number">4.4</span> Forme
    d’exploitation](#sec-codelist-farmtype)
  - [<span class="toc-section-number">4.5</span>
    Sexe](#sec-codelist-gender)
  - [<span class="toc-section-number">4.6</span> Statut d’annonce de
    l’équidé](#sec-codelist-equidnotificationstate)
  - [<span class="toc-section-number">4.7</span> Statut de l’historique
    de l’animal](#sec-codelist-animalhistorystate)
  - [<span class="toc-section-number">4.8</span> Type d’utilisation
    (bovins, ovins, caprins)](#sec-codelist-animaltypeofuse)
  - [<span class="toc-section-number">4.9</span> Type d’utilisation
    (équidés)](#sec-codelist-equidtypeofusage)
  - [<span class="toc-section-number">4.10</span> Type de
    mouvement](#sec-codelist-notificationtype)
- [<span class="toc-section-number">5</span> Considérations de
  sécurité](#sec-safety-consideration)
- [<span class="toc-section-number">6</span> Clause de
  non-responsabilité](#sec-disclaimer)
- [<span class="toc-section-number">7</span> Droits
  d’auteur](#sec-copyrights)
- [<span class="toc-section-number">8</span> Annexe A -
  Références](#sec-appendix-a)
- [<span class="toc-section-number">9</span> Annexe B - Collaboration et
  Vérification](#sec-appendix-b)
- [<span class="toc-section-number">10</span> Annexe C - Abréviations et
  glossaire](#sec-appendix-c)
- [<span class="toc-section-number">11</span> Annexe D - Correspondance
  avec l’interface de la BDTA](#sec-appendix-d)
- [<span class="toc-section-number">12</span> Annexe E - Modifications
  par rapport à la version précédente](#sec-appendix-e)
- [<span class="toc-section-number">13</span> Annexe F - Table des
  illustrations](#sec-appendix-f)
- [<span class="toc-section-number">14</span> Annexe G - Liste des
  tableaux](#sec-appendix-g)

# Remarque

Dans le présent document, les désignations de personnes sont formulées
de manière épicène (neutre du point de vue du genre). Le guide de la
Chancellerie fédérale sert de base. Selon la situation, on utilise des
formulations paires (citoyennes et citoyens), des formes abstraites
(personne assurée), des formes neutres ou des périphrases sans référence
à la personne. L’usage du masculin générique n’est pas autorisé. Les
formes complètes sont employées dans le texte continu, c’est-à-dire dans
les textes composés de phrases rédigées. Dans les passages de texte
raccourcis, notamment dans les tableaux, des formes abrégées peuvent
être utilisées. La forme abrégée s’utilise alors avec une barre oblique,
mais sans trait d’omission (rapporteur/euse). L’astérisque de genre et
les typographies similaires ne sont pas utilisés.

# Introduction

## Statut

En cours : L’utilisation n’est autorisée qu’au sein du groupe spécialisé
et du comité d’experts.

## Domaine d’application

Le présent document décrit sémantiquement les données de la banque de
données sur le trafic des animaux (BDTA), afin de permettre également
aux spécialistes sans connaissances informatiques approfondies de mieux
comprendre ces données.

## La notification du trafic des animaux en Suisse

Dans les années 1990, l’agriculture et l’industrie alimentaire suisses
ont été fortement mises à l’épreuve par l’épizootie «ESB». Lorsque la
transmissibilité de la maladie de l’animal à l’être humain s’est
confirmée en 1996, cela a provoqué une grande incertitude. Les attentes
en matière de sécurité des denrées alimentaires d’origine animale ont
augmenté en conséquence, de même que la conscience de l’importance du
contrôle des denrées alimentaires. L’approche «de l’étable à la table»
s’est imposée. La surveillance basée sur les risques, la traçabilité
sans faille des animaux de rente, le contrôle du trafic des animaux,
l’obligation de déclarer la provenance ainsi que les contrôles de
qualité tout au long de la chaîne de production et de transformation
constituent depuis lors la base d’un niveau élevé de sécurité
alimentaire \[Bundesrat 2015\].

L’expérience de l’ESB a conduit en 1999 à la création d’une banque de
données nationale sur le trafic des animaux (BDTA). L’article 7a ainsi
que les articles 13 à 15 de la loi sur les épizooties \[TSG\] et le
titre 2, sections 1, 1a et 2a de l’ordonnance sur les épizooties \[TSV\]
énoncent les dispositions légales fondamentales relatives à
l’identification/au marquage et à l’enregistrement des animaux de rente
ainsi qu’aux obligations d’annonce correspondantes. Elles s’alignent sur
la législation européenne en la matière \[EUR-Lex\] (règlement (UE)
2016/429 sur les maladies animales transmissibles; règlement délégué
(UE) 2019/2035 concernant les établissements détenant des animaux
terrestres et les couvoirs ainsi que la traçabilité).

Si seuls les bovins étaient soumis à l’obligation d’annonce à partir de
1999, les porcs et les équidés ont suivi dès 2011, même si les porcs ne
font aujourd’hui encore pas l’objet d’annonces par animal individuel. À
partir de 2014, respectivement de 2020, l’obligation d’annonce à la BDTA
s’est également appliquée aux petits ruminants (moutons et chèvres). Au
début, en 2014, elle ne concernait que les abattoirs. Depuis 2014, il
existe également une obligation d’annonce pour la volaille
\[TVD-Verordnung, version du 1er janvier 2014, p. 20\]. Depuis janvier
2020, les détenteurs de petits ruminants sont eux aussi intégrés dans le
système d’annonce des animaux individuels \[IdTVD-V, annexe 1\].
L’identification et le marquage des animaux à onglons au moyen de
marques auriculaires, l’enregistrement individuel des bovins, des
moutons et des chèvres dans la BDTA, ainsi que l’annonce des entrées,
des sorties (l’animal quitte vivant une unité d’élevage), des
naissances, des importations, des exportations, des abattages, des
abattages à la ferme et des morts (l’animal est désannoncé comme n’étant
plus vivant) sont obligatoires pour tous les détenteurs d’animaux en
Suisse \[TSG, art. 14 et 15a\]. Les annonces sont en outre soumises à
des délais légaux \[TSV, art. 14\].

La BDTA fait partie d’un paysage systémique regroupant l’agriculture,
les affaires vétérinaires et la sécurité alimentaire. Le portail Agate
\[Agate\] en constitue la porte d’entrée centrale. La
<a href="#fig-system-map" class="quarto-xref">figure 1</a> présente les
systèmes informatiques et les organisations qui entourent la BDTA ainsi
que les données échangées entre eux.

<div id="fig-system-map">

<img src="../assets/img/tvd_system_map_fr.svg" class="lightbox"
style="width:100.0%" data-fig-align="center" />

Figure 1: Paysage systémique de la BDTA. Systèmes informatiques et
organisations qui entourent la banque de données sur le trafic des
animaux et flux de données entre eux, regroupés selon les domaines
agriculture, affaires vétérinaires et sécurité alimentaire.

</div>

L’ordonnance sur Identitas SA et la banque de données sur le trafic des
animaux \[IdTVD-V\] précise les contenus relatifs au trafic des animaux,
les tâches d’Identitas SA ainsi que les droits d’accès aux données.
L’importance de l’identification/du marquage des animaux de rente
dépasse largement la problématique des épizooties et a donc également
trouvé sa place dans la législation agricole \[LwG\] (loi sur
l’agriculture LAgr, art. 165g, 177 et 185) et dans diverses ordonnances
associées. Les données issues du trafic des animaux sont devenues un
élément indispensable de la mise en œuvre des mesures de politique
agricole, par exemple les paiements directs liés aux animaux \[DZV,
titre 2, chapitre 5, sections 7 à 9\], la détermination des flux
d’éléments nutritifs ou le monitoring agroenvironnemental
\[Agrarumweltmonitoring\]. Ces données servent en outre de base au
relevé des structures de l’agriculture suisse \[STRU\] et, plus
généralement, à la statistique agricole \[Agristat\]. La
<a href="#fig-system-map" class="quarto-xref">figure 1</a> montre
certains de ces flux de données.

Le système d’annonce du trafic des animaux s’est rapidement imposé tout
au long de la chaîne de valeur alimentaire. Les programmes assortis de
promesses en matière de bien-être animal, de traçabilité et de
provenance s’y appuient \[Labelbase; Proviande\]. La diversité des
informations sur les animaux issues du système d’annonce du trafic des
animaux se reflète également dans les jeux de données publiquement
disponibles de la plateforme Open Data Tierstatistik \[Tierstatistik\].

La description technique des interfaces figurant dans le présent
document se fonde sur la description technique de service AnimalTracing
v1.32.1 ainsi que sur la spécification openAPI v1.0 \[AnimalTracing
openAPI\].

## Renvois

Interfaces: AnimalTracing API, description technique de service
AnimalTracing

# Noms abrégés et espaces de noms

Dans le diagramme et les tableaux, les classes, les attributs et les
valeurs sont désignés par des noms abrégés, p. ex. `:animal` ou
`eCH-0261:LocalUnit`. La partie qui précède les deux-points est un
préfixe. Il représente le début d’un nom unique au niveau mondial,
appelé IRI, qui est construit comme une adresse web. Le
<a href="#tbl-namespaces" class="quarto-xref">tableau 1</a> présente
tous les préfixes utilisés dans le présent document. L’IRI complète de
`genus:Cattle` est
<https://agriculture.ld.admin.ch/eCH-0309/1/genus/Cattle>. Une IRI est
avant tout un nom. Elle ne peut être consultée que si son éditeur met
des informations à disposition à cette adresse. Les IRI du présent
document (avec l’espace de noms
`https://agriculture.ld.admin.ch/eCH-0309/1/`) sont mises à disposition
par l’OFAG sur LINDAS, le service Linked Data de la Confédération. Elles
peuvent donc être consultées. Les préfixes tels que `eCH-0261:`
indiquent qu’un terme est repris d’un autre standard, en l’occurrence
eCH-0261 \[eCH-0261 1.1.0\]. L’espace de noms est défini par eCH-0261
lui-même, mais rien n’est consultable à ces IRI. La spécification Turtle
décrit comment ces [*prefixed
names*](https://www.w3.org/TR/turtle/#prefixed-name) sont résolus
\[Turtle\].

<div id="tbl-namespaces">

Tableau 1: Espaces de noms utilisés dans eCH-0309 – Données sur le
trafic des animaux.

| Préfixe   | Espace de noms                                       |
|:----------|:-----------------------------------------------------|
| :         | https://agriculture.ld.admin.ch/eCH-0309/1/          |
| codelist: | https://agriculture.ld.admin.ch/eCH-0309/1/codelist/ |
| eCH-0261: | http://www.ech.ch/xmlns/ech-0261/1/                  |
| genus:    | https://agriculture.ld.admin.ch/eCH-0309/1/genus/    |
| schema:   | http://schema.org/                                   |
| xsd:      | http://www.w3.org/2001/XMLSchema#                    |

</div>

# Modèle de données

Le modèle de données décrit les données de la BDTA au niveau sémantique,
c’est-à-dire métier. Il ne couvre donc pas tous les champs de
l’interface de la BDTA. Les domaines de valeurs étendus, comme les
races, ne sont pas énumérés. La correspondance entre les attributs
décrits et l’interface de la BDTA figure à l’[annexe
D](#sec-appendix-d).

<div id="fig-uml">

<img src="../assets/img/uml.png" class="lightbox"
style="width:100.0%" />

Figure 2: Diagramme UML du modèle de données eCH-0309.

</div>

La <a href="#fig-uml" class="quarto-xref">figure 2</a> présente les
classes du modèle de données et leurs relations. Chaque rectangle
représente une classe. Les classes contiennent une sélection d’attributs
avec le nombre minimal et maximal de valeurs: `[1..1]` signifie
exactement une valeur, `[0..1]` au plus une. Les flèches décrivent les
relations entre deux classes. Une flèche mène de la classe qui possède
la relation à la classe vers laquelle le renvoi est fait. Elle porte le
nom de la relation tel qu’il est utilisé dans les tableaux consacrés aux
différentes classes et dans les données. Le nombre s’applique dans le
sens de la flèche: `:animal [1..1]` signifie qu’une notification
d’animal individuel se rapporte à exactement un animal individuel. Aucun
nombre n’est indiqué pour le sens inverse; le plus souvent, il peut y en
avoir un nombre quelconque, ainsi un nombre quelconque de notifications
peut se rapporter à un animal individuel. Lorsque le nombre dépend de
l’espèce d’animal de rente, le diagramme montre le cas général; les
règles exactes figurent dans les sections consacrées aux différentes
classes. Plusieurs relations entre les mêmes classes sont représentées
par une seule flèche. La ligne munie d’un triangle relie une classe à sa
classe supérieure, vers laquelle le triangle pointe: un ruminant et un
équidé sont chacun un animal individuel et possèdent, outre les
attributs représentés, tous les attributs de l’animal individuel. Les
attributs sont décrits dans les sections consacrées aux différentes
classes, les valeurs admises des domaines de valeurs à la
<a href="#sec-code-lists" class="quarto-xref">section 4</a>.

## Unité juridique

L’unité juridique au sens de l’eCH-0108 est une personne morale (p. ex.
société anonyme, Sàrl), une société de personnes (p. ex. société en nom
collectif) ou une personne physique exerçant une activité indépendante
qui est soumise à la loi fédérale sur le numéro d’identification des
entreprises (LIDE) et qui est inscrite au registre IDE. Elle identifie
par exemple le sujet fiscal pour les autorités fiscales ou la personne
assujettie aux cotisations d’assurances sociales. L’unité juridique est
identifiée par son IDE. Le système maître de ces données est le registre
IDE de l’OFS. Les systèmes agricoles cantonaux en reprennent l’IDE et le
livrent à SIPA, dont la BDTA obtient les données. Les attributs sont
décrits dans
l’[eCH-0108](https://ech.ch/sites/default/files/imce/eCH-Dossier/eCH-Dossier_PDF_Publikationen/Hauptdokument/STAN_d_DEF_2023-12-21_eCH-0108_V6.0.0_Unternehmensstammdaten%20Unternehmensregister.pdf),
chapitre 3.1. Les organisations et les personnes sans IDE reçoivent à la
place, dans la BDTA, un numéro d’organisation attribué par Identitas SA
(OId-BDTA, art. 2, let. e<sup>quater</sup>).

### Aperçu

<div class="ech-facts">

Classe  
[eCH-0261:LegalUnit](http://www.ech.ch/xmlns/ech-0261/1/LegalUnit)

</div>

## Détenteur d’animaux

Est détenteur d’animaux au sens de la BDTA quiconque gère une unité
d’élevage (voir Unité locale) pour son propre compte et à ses risques et
périls (OId-BDTA, art. 2, let. a). Pour les unités d’élevage agricoles,
il s’agit de l’exploitant de l’exploitation (OTerm, art. 2 et 11a).
Comme la BDTA utilise la notion plus large d’unité d’élevage, les
détenteurs d’animaux comprennent aussi p. ex. les responsables
d’abattoirs ou de cliniques vétérinaires qui ne sont pas exploitants au
sens de l’OTerm. Un détenteur d’animaux peut être responsable de
plusieurs unités d’élevage, p. ex. des unités de production d’une
exploitation à l’année et d’une ou de plusieurs exploitations
d’estivage.

La responsabilité des notifications incombe au détenteur d’animaux pour
toutes les espèces d’animaux de rente à l’exception des équidés. Pour
les équidés, elle incombe au propriétaire ou à la propriétaire.

### Aperçu

<div class="ech-facts">

Classe  
[:AnimalKeeper](https://agriculture.ld.admin.ch/eCH-0309/1/AnimalKeeper)

</div>

## Unité locale

Une unité locale au sens de
l’[eCH-0108](https://ech.ch/sites/default/files/imce/eCH-Dossier/eCH-Dossier_PDF_Publikationen/Hauptdokument/STAN_d_DEF_2023-12-21_eCH-0108_V6.0.0_Unternehmensstammdaten%20Unternehmensregister.pdf),
chapitre 1.5, est une installation située en un lieu déterminé où
s’exerce une activité économique. Elle est identifiée par son numéro REE
et toujours rattachée à une unité juridique (ou entreprise). Elle peut
se composer d’un ou de plusieurs bâtiments, chacun identifié par un
EGID. L’EGID attribué au numéro REE se rapporte au «centre» de l’unité
locale, respectivement à son bâtiment principal.

Dans la BDTA, les unités locales sont appelées «unités d’élevage». Les
cantons saisissent les unités d’élevage et livrent les données au
système d’information sur la politique agricole SIPA, exploité par
l’OFAG (OFE, art. 7 et 18a). La BDTA obtient les données de SIPA
(OId-BDTA, art. 12, let. a), et Identitas SA attribue un numéro BDTA à
chaque unité d’élevage (OId-BDTA, art. 15).

Les bases légales donnent à la notion d’unité d’élevage une portée
différente. Selon l’OTerm, il s’agit des étables et installations
servant à la garde régulière d’animaux sur une unité de production ou
sur une exploitation d’estivage ou de pâturages communautaires (OTerm,
art. 11). La BDTA utilise la notion plus large de l’OFE (OId-BDTA, art.
2, let. b). Outre ces unités d’élevage agricoles, celle-ci comprend
aussi les troupeaux en transhumance, les entreprises de marchands de
bétail disposant d’étables, les cliniques vétérinaires, les abattoirs,
les marchés de bétail et manifestations semblables, les unités d’élevage
non commerciales ainsi que les exploitations aquacoles (OFE, art. 6,
let. o). La forme d’exploitation indique de quel type d’unité d’élevage
il s’agit.

Une unité d’élevage n’est donc pas la même chose qu’une exploitation
agricole. Une exploitation peut comprendre plusieurs unités de
production (OTerm, art. 2, al. 2, et art. 6). Si une unité de production
s’étend sur plusieurs cantons, il existe une unité d’élevage par canton
(OTerm, art. 11, al. 4). Selon le cas, l’unité locale dotée d’un numéro
BDTA est une exploitation entière (p. ex. une exploitation à l’année ou
une exploitation d’estivage), une unité de production ou une unité
locale distincte de la forme d’exploitation «unité d’élevage». La BDTA
n’enregistre pas à quelle exploitation ou unité de production appartient
une unité d’élevage. Pour des évaluations par exploitation, les données
de la BDTA doivent donc être reliées aux données d’exploitation de SIPA
au moyen du numéro REE.

### Aperçu

<div class="ech-facts">

Classe  
[eCH-0261:LocalUnit](http://www.ech.ch/xmlns/ech-0261/1/LocalUnit)

</div>

### Propriétés

Le tableau suivant explique à titre d’exemple quelques attributs d’une
unité locale. La BDTA contient d’autres attributs.

<table style="width:99%;">
<colgroup>
<col style="width: 50%" />
<col style="width: 39%" />
<col style="width: 9%" />
</colgroup>
<thead>
<tr>
<th style="text-align: left;">Description</th>
<th style="text-align: left;">Détails</th>
<th style="text-align: right;">Cardinalité</th>
</tr>
</thead>
<tbody>
<tr>
<td style="text-align: left;"><strong>Détenteur d’animaux</strong> (<a
href="https://agriculture.ld.admin.ch/eCH-0309/1/animalKeeper">:animalKeeper</a>):
Détenteur d’animaux qui gère l’unité locale. Dans la BDTA, l’attribut
«mainUid» contient à cet effet l’IDE de l’unité juridique.</td>
<td style="text-align: left;"><ul>
<li>Type: <a href="#sec-nodeshape-animalkeeper">Détenteur
d’animaux</a></li>
</ul></td>
<td style="text-align: right;">1..1</td>
</tr>
<tr>
<td style="text-align: left;"><strong>Numéro BDTA</strong> (<a
href="https://agriculture.ld.admin.ch/eCH-0309/1/tvdNumber">:tvdNumber</a>):
Numéro sous lequel la BDTA gère l’unité locale (unité d’élevage). Il
complète le numéro REE et comporte sept chiffres.</td>
<td style="text-align: left;"><ul>
<li>Type: Nombre entier (<a
href="http://www.w3.org/2001/XMLSchema#integer">xsd:integer</a>)</li>
<li>Plage de valeurs: ≥ 1000000, ≤ 9999999</li>
</ul></td>
<td style="text-align: right;">1..1</td>
</tr>
<tr>
<td style="text-align: left;"><strong>Forme d’exploitation</strong> (<a
href="https://agriculture.ld.admin.ch/eCH-0309/1/farmType">:farmType</a>):
Forme d’exploitation de l’unité locale telle que le canton la saisit.
Elle indique de quel type d’unité d’élevage il s’agit.</td>
<td style="text-align: left;"><ul>
<li>Type: <a
href="http://schema.org/CategoryCode">schema:CategoryCode</a>, voir la
liste de codes <a href="#sec-codelist-farmtype">Forme
d’exploitation</a></li>
</ul></td>
<td style="text-align: right;">1..1</td>
</tr>
<tr>
<td style="text-align: left;"><strong>Statut BVD</strong> (<a
href="https://agriculture.ld.admin.ch/eCH-0309/1/bvdState">:bvdState</a>):
Statut BVD de l’unité locale, pour le genre bovins.</td>
<td style="text-align: left;"><ul>
<li>Type: Chaîne de caractères (<a
href="http://www.w3.org/2001/XMLSchema#string">xsd:string</a>)</li>
<li>Valeurs: <code>Undefined</code>, <code>Blocked</code>,
<code>AnimalBlocked</code>, <code>NotBlocked</code>,
<code>ConditionalBlocked</code>, <code>BvdFree</code>,
<code>NotBvdFree</code>, <code>NotBvdFreeBlocked</code></li>
</ul></td>
<td style="text-align: right;">0..1</td>
</tr>
<tr>
<td style="text-align: left;"><strong>Statut piétin</strong> (<a
href="https://agriculture.ld.admin.ch/eCH-0309/1/footRotState">:footRotState</a>):
Statut piétin de l’unité locale, pour le genre ovins.</td>
<td style="text-align: left;"><ul>
<li>Type: Chaîne de caractères (<a
href="http://www.w3.org/2001/XMLSchema#string">xsd:string</a>)</li>
<li>Valeurs: <code>Undefined</code>, <code>Free</code>,
<code>NotTested</code>, <code>Blocked</code></li>
</ul></td>
<td style="text-align: right;">0..1</td>
</tr>
</tbody>
</table>

## Animal individuel

Un animal de rente identifié individuellement. Dans la banque de données
sur le trafic des animaux, les animaux des catégories bovins, ovins,
caprins et équidés sont enregistrés comme animaux individuels ; ils sont
identifiés de manière univoque par leur numéro de marque auriculaire, ou
par l’UELN pour les équidés. Aucun animal individuel n’est tenu pour les
porcs et la volaille, mais uniquement des notifications de groupe.
Chaque animal individuel est soit un ruminant (bovin, ovin, caprin),
soit un équidé ; cette classe décrit les informations qui valent pour
les deux.

### Aperçu

<div class="ech-facts">

Classe  
[:Animal](https://agriculture.ld.admin.ch/eCH-0309/1/Animal)

</div>

### Propriétés

Le tableau suivant explique à titre d’exemple quelques attributs d’un
animal. La BDTA contient d’autres attributs.

<table style="width:99%;">
<colgroup>
<col style="width: 52%" />
<col style="width: 37%" />
<col style="width: 9%" />
</colgroup>
<thead>
<tr>
<th style="text-align: left;">Description</th>
<th style="text-align: left;">Détails</th>
<th style="text-align: right;">Cardinalité</th>
</tr>
</thead>
<tbody>
<tr>
<td style="text-align: left;"><strong>Mère</strong> (<a
href="https://agriculture.ld.admin.ch/eCH-0309/1/mother">:mother</a>):
Un animal individuel a au plus une mère.</td>
<td style="text-align: left;"><ul>
<li>Type: <a href="#sec-nodeshape-animal">Animal individuel</a></li>
</ul></td>
<td style="text-align: right;">0..1</td>
</tr>
<tr>
<td style="text-align: left;"><strong>Emplacement actuel</strong> (<a
href="https://agriculture.ld.admin.ch/eCH-0309/1/currentLocalUnit">:currentLocalUnit</a>):
Unité locale sur laquelle l’animal se trouve actuellement</td>
<td style="text-align: left;"><ul>
<li>Type: <a href="#sec-nodeshape-localunit">Unité locale</a></li>
</ul></td>
<td style="text-align: right;">0..1</td>
</tr>
<tr>
<td style="text-align: left;"><strong>Identifiant</strong> (<a
href="https://agriculture.ld.admin.ch/eCH-0309/1/identifier">:identifier</a>):
Numéro de marque auriculaire, UELN pour les équidés</td>
<td style="text-align: left;"><ul>
<li>Type: Chaîne de caractères (<a
href="http://www.w3.org/2001/XMLSchema#string">xsd:string</a>)</li>
<li>Longueur: ≤ 15 caractères</li>
</ul></td>
<td style="text-align: right;">1..1</td>
</tr>
<tr>
<td style="text-align: left;"><strong>Espèce d’animal de rente</strong>
(<a
href="https://agriculture.ld.admin.ch/eCH-0309/1/genus">:genus</a>)</td>
<td style="text-align: left;"><ul>
<li>Type: <a
href="http://schema.org/CategoryCode">schema:CategoryCode</a>, voir la
liste de codes <a href="#sec-codelist-genus">Espèce d’animal de
rente</a></li>
</ul></td>
<td style="text-align: right;">1..1</td>
</tr>
<tr>
<td style="text-align: left;"><strong>Sexe</strong> (<a
href="https://agriculture.ld.admin.ch/eCH-0309/1/gender">:gender</a>)</td>
<td style="text-align: left;"><ul>
<li>Type: <a
href="http://schema.org/CategoryCode">schema:CategoryCode</a>, voir la
liste de codes <a href="#sec-codelist-gender">Sexe</a></li>
</ul></td>
<td style="text-align: right;">0..1</td>
</tr>
<tr>
<td style="text-align: left;"><strong>Date de naissance</strong> (<a
href="https://agriculture.ld.admin.ch/eCH-0309/1/dateOfBirth">:dateOfBirth</a>)</td>
<td style="text-align: left;"><ul>
<li>Type: Date (<a
href="http://www.w3.org/2001/XMLSchema#date">xsd:date</a>)</li>
</ul></td>
<td style="text-align: right;">0..1</td>
</tr>
<tr>
<td style="text-align: left;"><strong>Date de mort</strong> (<a
href="https://agriculture.ld.admin.ch/eCH-0309/1/dateOfDeath">:dateOfDeath</a>)</td>
<td style="text-align: left;"><ul>
<li>Type: Date (<a
href="http://www.w3.org/2001/XMLSchema#date">xsd:date</a>)</li>
</ul></td>
<td style="text-align: right;">0..1</td>
</tr>
<tr>
<td style="text-align: left;"><strong>Castré</strong> (<a
href="https://agriculture.ld.admin.ch/eCH-0309/1/castrated">:castrated</a>):
Indique si l’animal est castré. Uniquement pour les bovins et les
équidés.</td>
<td style="text-align: left;"><ul>
<li>Type: Booléen (<a
href="http://www.w3.org/2001/XMLSchema#boolean">xsd:boolean</a>)</li>
</ul></td>
<td style="text-align: right;">0..1</td>
</tr>
<tr>
<td style="text-align: left;"><strong>Nom</strong> (<a
href="https://agriculture.ld.admin.ch/eCH-0309/1/name">:name</a>): Nom
de l’animal</td>
<td style="text-align: left;"><ul>
<li>Type: Chaîne de caractères (<a
href="http://www.w3.org/2001/XMLSchema#string">xsd:string</a>)</li>
</ul></td>
<td style="text-align: right;">0..1</td>
</tr>
<tr>
<td style="text-align: left;"><strong>Race</strong> (<a
href="https://agriculture.ld.admin.ch/eCH-0309/1/breed">:breed</a>):
Race de l’animal. La BDTA tient pour chaque espèce d’animal de rente un
domaine de valeurs propre comptant de plusieurs dizaines à environ 200
races. Ces valeurs ne sont pas énumérées dans le présent document ; les
domaines de valeurs de la BDTA font foi.</td>
<td style="text-align: left;"><ul>
<li>Type: Chaîne de caractères (<a
href="http://www.w3.org/2001/XMLSchema#string">xsd:string</a>)</li>
</ul></td>
<td style="text-align: right;">0..1</td>
</tr>
</tbody>
</table>

### Règles

Castré n’est enregistré que pour les bovins et les équidés, pas pour les
ovins et les caprins.

Chaque animal individuel est soit un ruminant, soit un équidé.

## Ruminant

Sous-classe de la classe animal individuel pour les animaux des espèces
bovins, ovins et caprins. Tous les attributs de la classe animal
individuel s’appliquent également aux ruminants ; cette classe décrit
les informations supplémentaires qui ne sont pas enregistrées pour les
équidés.

### Aperçu

<div class="ech-facts">

Classe  
[:Ruminant](https://agriculture.ld.admin.ch/eCH-0309/1/Ruminant)

</div>

### Propriétés

<table style="width:99%;">
<colgroup>
<col style="width: 48%" />
<col style="width: 42%" />
<col style="width: 7%" />
</colgroup>
<thead>
<tr>
<th style="text-align: left;">Description</th>
<th style="text-align: left;">Détails</th>
<th style="text-align: right;">Cardinalité</th>
</tr>
</thead>
<tbody>
<tr>
<td style="text-align: left;"><strong>Père</strong> (<a
href="https://agriculture.ld.admin.ch/eCH-0309/1/father">:father</a>):
Un ruminant a au plus un père.</td>
<td style="text-align: left;"><ul>
<li>Type: <a href="#sec-nodeshape-ruminant">Ruminant</a></li>
</ul></td>
<td style="text-align: right;">0..1</td>
</tr>
<tr>
<td style="text-align: left;"><strong>Espèce d’animal de rente</strong>
(<a
href="https://agriculture.ld.admin.ch/eCH-0309/1/genus">:genus</a>)</td>
<td style="text-align: left;"><ul>
<li>Valeurs:
<ul>
<li>Bovins (<a
href="https://agriculture.ld.admin.ch/eCH-0309/1/genus/Cattle">genus:Cattle</a>)</li>
<li>Ovins (<a
href="https://agriculture.ld.admin.ch/eCH-0309/1/genus/Sheep">genus:Sheep</a>)</li>
<li>Caprins (<a
href="https://agriculture.ld.admin.ch/eCH-0309/1/genus/Goat">genus:Goat</a>)</li>
</ul></li>
</ul></td>
<td style="text-align: right;">1..1</td>
</tr>
<tr>
<td style="text-align: left;"><strong>Statut de l’historique de
l’animal</strong> (<a
href="https://agriculture.ld.admin.ch/eCH-0309/1/historyState">:historyState</a>):
Statut de l’historique de l’animal à la date de la requête.</td>
<td style="text-align: left;"><ul>
<li>Type: <a
href="http://schema.org/CategoryCode">schema:CategoryCode</a>, voir la
liste de codes <a href="#sec-codelist-animalhistorystate">Statut de
l’historique de l’animal</a></li>
</ul></td>
<td style="text-align: right;">1..1</td>
</tr>
<tr>
<td style="text-align: left;"><strong>Type d’utilisation</strong> (<a
href="https://agriculture.ld.admin.ch/eCH-0309/1/typeOfUse">:typeOfUse</a>)</td>
<td style="text-align: left;"><ul>
<li>Type: <a
href="http://schema.org/CategoryCode">schema:CategoryCode</a>, voir la
liste de codes <a href="#sec-codelist-animaltypeofuse">Type
d’utilisation (bovins, ovins, caprins)</a></li>
</ul></td>
<td style="text-align: right;">0..1</td>
</tr>
<tr>
<td style="text-align: left;"><strong>Statut de vaccination DNC</strong>
(<a
href="https://agriculture.ld.admin.ch/eCH-0309/1/lsdVaccinationState">:lsdVaccinationState</a>):
Statut de vaccination contre la dermatose nodulaire contagieuse (DNC).
Uniquement pour les bovins.</td>
<td style="text-align: left;"><ul>
<li>Type: Chaîne de caractères (<a
href="http://www.w3.org/2001/XMLSchema#string">xsd:string</a>)</li>
<li>Valeurs: <code>Undefined</code>, <code>Vaccinated</code></li>
</ul></td>
<td style="text-align: right;">0..1</td>
</tr>
<tr>
<td style="text-align: left;"><strong>Date de vaccination DNC</strong>
(<a
href="https://agriculture.ld.admin.ch/eCH-0309/1/lsdVaccinationDate">:lsdVaccinationDate</a>):
Date de la vaccination contre la dermatose nodulaire contagieuse (DNC).
Uniquement pour les bovins.</td>
<td style="text-align: left;"><ul>
<li>Type: Date (<a
href="http://www.w3.org/2001/XMLSchema#date">xsd:date</a>)</li>
</ul></td>
<td style="text-align: right;">0..1</td>
</tr>
</tbody>
</table>

### Règles

Le statut et la date de vaccination DNC ne sont enregistrés que pour les
bovins, pas pour les ovins et les caprins.

## Équidé

Sous-classe de la classe animal individuel pour les animaux du genre
équidé (cheval, mulet, bardot, âne). Tous les attributs de la classe
animal individuel s’appliquent également aux équidés ; cette classe ne
décrit que les informations supplémentaires propres aux équidés. Pour
les équidés, la responsabilité des notifications incombe au propriétaire
et non au détenteur d’animaux. Un propriétaire est l’unité juridique qui
détient des équidés en propriété ; le terme n’est utilisé que pour les
propriétaires d’équidés.

### Aperçu

<div class="ech-facts">

Classe  
[:Equid](https://agriculture.ld.admin.ch/eCH-0309/1/Equid)

</div>

### Propriétés

<table style="width:99%;">
<colgroup>
<col style="width: 49%" />
<col style="width: 41%" />
<col style="width: 8%" />
</colgroup>
<thead>
<tr>
<th style="text-align: left;">Description</th>
<th style="text-align: left;">Détails</th>
<th style="text-align: right;">Cardinalité</th>
</tr>
</thead>
<tbody>
<tr>
<td style="text-align: left;"><strong>Propriétaire</strong> (<a
href="https://agriculture.ld.admin.ch/eCH-0309/1/owner">:owner</a>):
L’unité juridique qui détient l’équidé en propriété. Pour les équidés,
la responsabilité des notifications incombe au propriétaire et non au
détenteur d’animaux.</td>
<td style="text-align: left;"><ul>
<li>Type: <a href="#sec-nodeshape-legalunit">Unité juridique</a></li>
</ul></td>
<td style="text-align: right;">1..1</td>
</tr>
<tr>
<td style="text-align: left;"><strong>Mère génétique</strong> (<a
href="https://agriculture.ld.admin.ch/eCH-0309/1/geneticMother">:geneticMother</a>):
Un équidé a au plus une mère génétique.</td>
<td style="text-align: left;"><ul>
<li>Type: <a href="#sec-nodeshape-equid">Équidé</a></li>
</ul></td>
<td style="text-align: right;">0..1</td>
</tr>
<tr>
<td style="text-align: left;"><strong>Espèce d’animal de rente</strong>
(<a
href="https://agriculture.ld.admin.ch/eCH-0309/1/genus">:genus</a>)</td>
<td style="text-align: left;"><ul>
<li>Valeur obligatoire: <a
href="https://agriculture.ld.admin.ch/eCH-0309/1/genus/Equid">genus:Equid</a></li>
</ul></td>
<td style="text-align: right;">1..1</td>
</tr>
<tr>
<td style="text-align: left;"><strong>Catégorie de taille</strong> (<a
href="https://agriculture.ld.admin.ch/eCH-0309/1/withersClass">:withersClass</a>)</td>
<td style="text-align: left;"><ul>
<li>Type: <a
href="http://schema.org/CategoryCode">schema:CategoryCode</a>, voir la
liste de codes <a href="#sec-codelist-equidwithersclass">Catégorie de
taille</a></li>
</ul></td>
<td style="text-align: right;">1..1</td>
</tr>
<tr>
<td style="text-align: left;"><strong>Statut d’annonce</strong> (<a
href="https://agriculture.ld.admin.ch/eCH-0309/1/notificationState">:notificationState</a>):
Les équidés portent un statut d’annonce propre au lieu du statut de
l’historique de l’animal.</td>
<td style="text-align: left;"><ul>
<li>Type: <a
href="http://schema.org/CategoryCode">schema:CategoryCode</a>, voir la
liste de codes <a href="#sec-codelist-equidnotificationstate">Statut
d’annonce de l’équidé</a></li>
</ul></td>
<td style="text-align: right;">1..1</td>
</tr>
<tr>
<td style="text-align: left;"><strong>Type d’utilisation</strong> (<a
href="https://agriculture.ld.admin.ch/eCH-0309/1/typeOfEquidUsage">:typeOfEquidUsage</a>):
Les équidés utilisent un domaine de valeurs propre: animal de compagnie
ou animal de rente.</td>
<td style="text-align: left;"><ul>
<li>Type: <a
href="http://schema.org/CategoryCode">schema:CategoryCode</a>, voir la
liste de codes <a href="#sec-codelist-equidtypeofusage">Type
d’utilisation (équidés)</a></li>
</ul></td>
<td style="text-align: right;">1..1</td>
</tr>
<tr>
<td style="text-align: left;"><strong>Espèce d’équidé</strong> (<a
href="https://agriculture.ld.admin.ch/eCH-0309/1/species">:species</a>)</td>
<td style="text-align: left;"><ul>
<li>Type: <a
href="http://schema.org/CategoryCode">schema:CategoryCode</a>, voir la
liste de codes <a href="#sec-codelist-equidspecies">Espèce
d’équidé</a></li>
</ul></td>
<td style="text-align: right;">1..1</td>
</tr>
<tr>
<td style="text-align: left;"><strong>Numéro de puce
électronique</strong> (<a
href="https://agriculture.ld.admin.ch/eCH-0309/1/microchipNumber">:microchipNumber</a>):
Numéro de la puce électronique implantée, qui permet d’identifier
l’équidé en plus de l’UELN</td>
<td style="text-align: left;"><ul>
<li>Type: Chaîne de caractères (<a
href="http://www.w3.org/2001/XMLSchema#string">xsd:string</a>)</li>
</ul></td>
<td style="text-align: right;">0..1</td>
</tr>
<tr>
<td style="text-align: left;"><strong>Lieu de naissance</strong> (<a
href="https://agriculture.ld.admin.ch/eCH-0309/1/placeOfBirth">:placeOfBirth</a>):
Lieu où l’équidé est né, sous forme de texte libre (p. ex. le nom d’une
localité ou d’un lieu-dit). Pour les ruminants, le lieu de naissance
découle de l’unité locale de la notification de naissance.</td>
<td style="text-align: left;"><ul>
<li>Type: Chaîne de caractères (<a
href="http://www.w3.org/2001/XMLSchema#string">xsd:string</a>)</li>
</ul></td>
<td style="text-align: right;">0..1</td>
</tr>
</tbody>
</table>

## Notification d’animal individuel

Un événement concernant un animal individuel. Sont considérées comme
événements les notifications de mouvement, les notifications de données
de base, les modifications d’attributs individuels des données de base
ainsi que les notifications finales. Pour les ruminants, une
notification se rapporte toujours à l’unité locale où l’événement a eu
lieu et peut en outre indiquer l’unité locale de provenance ; elle est
annoncée par les personnes autorisées de l’unité d’élevage. Pour les
équidés, la responsabilité des notifications incombe au propriétaire :
une notification se rapporte toujours au propriétaire d’équidés
responsable, et une unité locale n’est pas indiquée dans tous les cas.

### Aperçu

<div class="ech-facts">

Classe  
[:AnimalNotification](https://agriculture.ld.admin.ch/eCH-0309/1/AnimalNotification)

</div>

### Propriétés

<table style="width:99%;">
<colgroup>
<col style="width: 53%" />
<col style="width: 37%" />
<col style="width: 9%" />
</colgroup>
<thead>
<tr>
<th style="text-align: left;">Description</th>
<th style="text-align: left;">Détails</th>
<th style="text-align: right;">Cardinalité</th>
</tr>
</thead>
<tbody>
<tr>
<td style="text-align: left;"><strong>Animal individuel</strong> (<a
href="https://agriculture.ld.admin.ch/eCH-0309/1/animal">:animal</a>):
Animal individuel auquel se rapporte la notification. Il existe au moins
une notification pour chaque animal individuel, p. ex. la naissance,
l’importation ou une entrée.</td>
<td style="text-align: left;"><ul>
<li>Type: <a href="#sec-nodeshape-animal">Animal individuel</a></li>
</ul></td>
<td style="text-align: right;">1..1</td>
</tr>
<tr>
<td style="text-align: left;"><strong>Unité locale</strong> (<a
href="https://agriculture.ld.admin.ch/eCH-0309/1/localUnit">:localUnit</a>):
Numéro REE de l’unité locale à laquelle se rapporte la notification.
Obligatoire pour les ruminants, facultatif pour les équidés.</td>
<td style="text-align: left;"><ul>
<li>Type: <a href="#sec-nodeshape-localunit">Unité locale</a></li>
</ul></td>
<td style="text-align: right;">0..1</td>
</tr>
<tr>
<td style="text-align: left;"><strong>Provenance</strong> (<a
href="https://agriculture.ld.admin.ch/eCH-0309/1/originLocalUnit">:originLocalUnit</a>):
Numéro REE de l’unité locale d’où provient l’animal</td>
<td style="text-align: left;"><ul>
<li>Type: <a href="#sec-nodeshape-localunit">Unité locale</a></li>
</ul></td>
<td style="text-align: right;">0..1</td>
</tr>
<tr>
<td style="text-align: left;"><strong>ID</strong> (<a
href="https://agriculture.ld.admin.ch/eCH-0309/1/id">:id</a>):
Identifiant univoque du mouvement, attribué par le système.</td>
<td style="text-align: left;"><ul>
<li>Type: Chaîne de caractères (<a
href="http://www.w3.org/2001/XMLSchema#string">xsd:string</a>)</li>
</ul></td>
<td style="text-align: right;">1..1</td>
</tr>
<tr>
<td style="text-align: left;"><strong>Propriétaire</strong> (<a
href="https://agriculture.ld.admin.ch/eCH-0309/1/owner">:owner</a>):
Propriétaire d’équidés responsable de la notification. Uniquement pour
les équidés, pour lesquels il est obligatoire.</td>
<td style="text-align: left;"><ul>
<li>Type: <a href="#sec-nodeshape-legalunit">Unité juridique</a></li>
</ul></td>
<td style="text-align: right;">0..1</td>
</tr>
<tr>
<td style="text-align: left;"><strong>Espèce d’animal de rente</strong>
(<a
href="https://agriculture.ld.admin.ch/eCH-0309/1/genus">:genus</a>)</td>
<td style="text-align: left;"><ul>
<li>Type: <a
href="http://schema.org/CategoryCode">schema:CategoryCode</a>, voir la
liste de codes <a href="#sec-codelist-genus">Espèce d’animal de
rente</a></li>
</ul></td>
<td style="text-align: right;">1..1</td>
</tr>
<tr>
<td style="text-align: left;"><strong>Type de mouvement</strong> (<a
href="https://agriculture.ld.admin.ch/eCH-0309/1/notificationType">:notificationType</a>)</td>
<td style="text-align: left;"><ul>
<li>Type: <a
href="http://schema.org/CategoryCode">schema:CategoryCode</a>, voir la
liste de codes <a href="#sec-codelist-notificationtype">Type de
mouvement</a></li>
</ul></td>
<td style="text-align: right;">1..1</td>
</tr>
<tr>
<td style="text-align: left;"><strong>Date de l’événement</strong> (<a
href="https://agriculture.ld.admin.ch/eCH-0309/1/eventDate">:eventDate</a>):
Date à laquelle l’événement a eu lieu</td>
<td style="text-align: left;"><ul>
<li>Type: Date (<a
href="http://www.w3.org/2001/XMLSchema#date">xsd:date</a>)</li>
</ul></td>
<td style="text-align: right;">1..1</td>
</tr>
<tr>
<td style="text-align: left;"><strong>Date d’annonce</strong> (<a
href="https://agriculture.ld.admin.ch/eCH-0309/1/notificationDate">:notificationDate</a>):
Date à laquelle l’événement a été annoncé</td>
<td style="text-align: left;"><ul>
<li>Type: Date (<a
href="http://www.w3.org/2001/XMLSchema#date">xsd:date</a>)</li>
</ul></td>
<td style="text-align: right;">1..1</td>
</tr>
</tbody>
</table>

### Règles

Une notification concernant un ruminant se rapporte à exactement une
unité locale et n’indique pas de propriétaire.

Une notification concernant un équidé se rapporte à exactement un
propriétaire d’équidés.

## Notification de groupe

Une notification de groupe est un événement concernant un groupe
d’animaux qui ne peuvent pas être identifiés individuellement. Les
notifications de groupe sont enregistrées pour les animaux des espèces
de rente porcs et volaille. Les individus d’un tel groupe ne sont donc
pas connus. Une notification se rapporte toujours à l’unité locale sur
laquelle l’événement a eu lieu. Les événements sont annoncés par les
personnes autorisées à notifier pour l’unité locale. Ils comprennent les
annonces de mise en place pour la volaille, les annonces de mouvement
pour les porcs ainsi que les annonces d’abattage de porcs (en têtes) et
de groupes de volaille (en kg).

### Aperçu

<div class="ech-facts">

Classe  
[:GroupNotification](https://agriculture.ld.admin.ch/eCH-0309/1/GroupNotification)

</div>

### Propriétés

<table style="width:99%;">
<colgroup>
<col style="width: 52%" />
<col style="width: 37%" />
<col style="width: 9%" />
</colgroup>
<thead>
<tr>
<th style="text-align: left;">Description</th>
<th style="text-align: left;">Détails</th>
<th style="text-align: right;">Cardinalité</th>
</tr>
</thead>
<tbody>
<tr>
<td style="text-align: left;"><strong>Unité locale</strong> (<a
href="https://agriculture.ld.admin.ch/eCH-0309/1/localUnit">:localUnit</a>):
Numéro REE de l’unité locale</td>
<td style="text-align: left;"><ul>
<li>Type: <a href="#sec-nodeshape-localunit">Unité locale</a></li>
</ul></td>
<td style="text-align: right;">1..1</td>
</tr>
<tr>
<td style="text-align: left;"><strong>Provenance</strong> (<a
href="https://agriculture.ld.admin.ch/eCH-0309/1/originLocalUnit">:originLocalUnit</a>):
Numéro REE de l’unité locale d’où provient l’animal</td>
<td style="text-align: left;"><ul>
<li>Type: <a href="#sec-nodeshape-localunit">Unité locale</a></li>
</ul></td>
<td style="text-align: right;">0..1</td>
</tr>
<tr>
<td style="text-align: left;"><strong>ID</strong> (<a
href="https://agriculture.ld.admin.ch/eCH-0309/1/id">:id</a>):
Identifiant du mouvement, univoque par espèce de rente et attribué par
le système.</td>
<td style="text-align: left;"><ul>
<li>Type: Chaîne de caractères (<a
href="http://www.w3.org/2001/XMLSchema#string">xsd:string</a>)</li>
</ul></td>
<td style="text-align: right;">1..1</td>
</tr>
<tr>
<td style="text-align: left;"><strong>Espèce d’animal de rente</strong>
(<a
href="https://agriculture.ld.admin.ch/eCH-0309/1/genus">:genus</a>)</td>
<td style="text-align: left;"><ul>
<li>Type: <a
href="http://schema.org/CategoryCode">schema:CategoryCode</a>, voir la
liste de codes <a href="#sec-codelist-genus">Espèce d’animal de
rente</a></li>
</ul></td>
<td style="text-align: right;">1..1</td>
</tr>
<tr>
<td style="text-align: left;"><strong>Information de groupe</strong> (<a
href="https://agriculture.ld.admin.ch/eCH-0309/1/groupInformation">:groupInformation</a>):
Uniquement pour la volaille, pas pour les porcs : une information de
groupe doit être indiquée pour les annonces de mise en place.</td>
<td style="text-align: left;"><ul>
<li>Type: Chaîne de caractères (<a
href="http://www.w3.org/2001/XMLSchema#string">xsd:string</a>)</li>
</ul></td>
<td style="text-align: right;">0..1</td>
</tr>
<tr>
<td style="text-align: left;"><strong>Type de mouvement</strong> (<a
href="https://agriculture.ld.admin.ch/eCH-0309/1/notificationType">:notificationType</a>)</td>
<td style="text-align: left;"><ul>
<li>Type: <a
href="http://schema.org/CategoryCode">schema:CategoryCode</a>, voir la
liste de codes <a href="#sec-codelist-notificationtype">Type de
mouvement</a></li>
</ul></td>
<td style="text-align: right;">1..1</td>
</tr>
<tr>
<td style="text-align: left;"><strong>Date de l’événement</strong> (<a
href="https://agriculture.ld.admin.ch/eCH-0309/1/eventDate">:eventDate</a>):
Date à laquelle l’événement a eu lieu</td>
<td style="text-align: left;"><ul>
<li>Type: Date (<a
href="http://www.w3.org/2001/XMLSchema#date">xsd:date</a>)</li>
</ul></td>
<td style="text-align: right;">1..1</td>
</tr>
<tr>
<td style="text-align: left;"><strong>Date d’annonce</strong> (<a
href="https://agriculture.ld.admin.ch/eCH-0309/1/notificationDate">:notificationDate</a>):
Date à laquelle l’événement a été annoncé</td>
<td style="text-align: left;"><ul>
<li>Type: Date (<a
href="http://www.w3.org/2001/XMLSchema#date">xsd:date</a>)</li>
</ul></td>
<td style="text-align: right;">1..1</td>
</tr>
<tr>
<td style="text-align: left;"><strong>Nombre</strong> (<a
href="https://agriculture.ld.admin.ch/eCH-0309/1/count">:count</a>):
Nombre d’animaux déplacés lors d’un mouvement (porcs/volaille)</td>
<td style="text-align: left;"><ul>
<li>Type: Nombre entier (<a
href="http://www.w3.org/2001/XMLSchema#integer">xsd:integer</a>)</li>
</ul></td>
<td style="text-align: right;">0..1</td>
</tr>
<tr>
<td style="text-align: left;"><strong>Poids</strong> (<a
href="https://agriculture.ld.admin.ch/eCH-0309/1/weight">:weight</a>):
Uniquement pour la volaille : poids total du groupe d’animaux en kg pour
les annonces d’abattage. Les abattages de porcs sont annoncés en nombre
de têtes (nombre).</td>
<td style="text-align: left;"><ul>
<li>Type: Nombre entier (<a
href="http://www.w3.org/2001/XMLSchema#integer">xsd:integer</a>)</li>
</ul></td>
<td style="text-align: right;">0..1</td>
</tr>
<tr>
<td style="text-align: left;"><strong>Type d’utilisation</strong> (<a
href="https://agriculture.ld.admin.ch/eCH-0309/1/typeOfUse">:typeOfUse</a>):
Type d’utilisation du groupe d’animaux (pour les animaux individuels il
figure sur la classe «Einzeltier»)</td>
<td style="text-align: left;"><ul>
<li>Type: <a
href="http://schema.org/CategoryCode">schema:CategoryCode</a>, voir la
liste de codes <a href="#sec-codelist-animaltypeofuse">Type
d’utilisation (bovins, ovins, caprins)</a></li>
</ul></td>
<td style="text-align: right;">0..1</td>
</tr>
<tr>
<td style="text-align: left;"><strong>Âge</strong> (<a
href="https://agriculture.ld.admin.ch/eCH-0309/1/age">:age</a>):
Uniquement pour la volaille, pas pour les porcs : l’âge doit être
indiqué en semaines pour les annonces de mise en place.</td>
<td style="text-align: left;"><ul>
<li>Type: Nombre entier (<a
href="http://www.w3.org/2001/XMLSchema#integer">xsd:integer</a>)</li>
</ul></td>
<td style="text-align: right;">0..1</td>
</tr>
</tbody>
</table>

## Séjour

La période pendant laquelle un animal individuel se trouve sur une unité
locale. La BDTA déduit les séjours des notifications d’entrée et de
sortie. Mis bout à bout, ils forment l’historique d’un animal, tel qu’il
est nécessaire par exemple pour la traçabilité en cas d’épizootie. Un
séjour sans date de sortie est encore en cours. Pour les équidés, un
séjour peut avoir lieu à l’étranger ; aucune unité locale n’est alors
indiquée.

### Aperçu

<div class="ech-facts">

Classe  
[:Stay](https://agriculture.ld.admin.ch/eCH-0309/1/Stay)

</div>

### Propriétés

<table style="width:99%;">
<colgroup>
<col style="width: 50%" />
<col style="width: 39%" />
<col style="width: 9%" />
</colgroup>
<thead>
<tr>
<th style="text-align: left;">Description</th>
<th style="text-align: left;">Détails</th>
<th style="text-align: right;">Cardinalité</th>
</tr>
</thead>
<tbody>
<tr>
<td style="text-align: left;"><strong>Animal individuel</strong> (<a
href="https://agriculture.ld.admin.ch/eCH-0309/1/animal">:animal</a>):
Animal individuel qui séjourne sur l’unité locale</td>
<td style="text-align: left;"><ul>
<li>Type: <a href="#sec-nodeshape-animal">Animal individuel</a></li>
</ul></td>
<td style="text-align: right;">1..1</td>
</tr>
<tr>
<td style="text-align: left;"><strong>Unité locale</strong> (<a
href="https://agriculture.ld.admin.ch/eCH-0309/1/localUnit">:localUnit</a>):
Unité locale sur laquelle l’animal séjourne. Manque pour un séjour à
l’étranger.</td>
<td style="text-align: left;"><ul>
<li>Type: <a href="#sec-nodeshape-localunit">Unité locale</a></li>
</ul></td>
<td style="text-align: right;">0..1</td>
</tr>
<tr>
<td style="text-align: left;"><strong>Date d’entrée</strong> (<a
href="https://agriculture.ld.admin.ch/eCH-0309/1/dateOfArrival">:dateOfArrival</a>):
Date à laquelle l’animal est arrivé sur l’unité locale</td>
<td style="text-align: left;"><ul>
<li>Type: Date (<a
href="http://www.w3.org/2001/XMLSchema#date">xsd:date</a>)</li>
</ul></td>
<td style="text-align: right;">1..1</td>
</tr>
<tr>
<td style="text-align: left;"><strong>Date de sortie</strong> (<a
href="https://agriculture.ld.admin.ch/eCH-0309/1/dateOfLeaving">:dateOfLeaving</a>):
Date à laquelle l’animal a quitté l’unité locale. Si elle manque,
l’animal s’y trouve encore.</td>
<td style="text-align: left;"><ul>
<li>Type: Date (<a
href="http://www.w3.org/2001/XMLSchema#date">xsd:date</a>)</li>
</ul></td>
<td style="text-align: right;">0..1</td>
</tr>
<tr>
<td style="text-align: left;"><strong>À l’étranger</strong> (<a
href="https://agriculture.ld.admin.ch/eCH-0309/1/abroad">:abroad</a>):
Uniquement pour les équidés : indique si l’équidé se trouvait à
l’étranger pendant le séjour</td>
<td style="text-align: left;"><ul>
<li>Type: Booléen (<a
href="http://www.w3.org/2001/XMLSchema#boolean">xsd:boolean</a>)</li>
</ul></td>
<td style="text-align: right;">0..1</td>
</tr>
</tbody>
</table>

# Domaines de valeurs

Les domaines de valeurs suivants définissent les valeurs admises pour
les attributs correspondants du modèle de données
(<a href="#sec-data-model" class="quarto-xref">section 3</a>). Chaque
domaine de valeurs est modélisé comme `schema:CategoryCodeSet` et
chacune de ses valeurs comme `schema:CategoryCode`. La correspondance
entre les codes et les énumérations de l’interface de la BDTA figure à
l’[annexe D](#sec-appendix-d).

## Catégorie de taille

Classification des équidés en deux catégories selon leur hauteur au
garrot.

<div id="tbl-codelist-equidwithersclass">

Tableau 2: Valeurs de la liste de codes Catégorie de taille.

| Code | Nom | Description |
|:---|:---|:---|
| [`GreaterThan148cm`](https://agriculture.ld.admin.ch/eCH-0309/1/equidwithersclass/GreaterThan148cm) | Hauteur au garrot supérieure à 148 cm | Équidés d’une hauteur au garrot supérieure à 148 cm |
| [`LessOrEqualThan148cm`](https://agriculture.ld.admin.ch/eCH-0309/1/equidwithersclass/LessOrEqualThan148cm) | Hauteur au garrot jusqu’à 148 cm | Équidés d’une hauteur au garrot de 148 cm au plus |

</div>

## Espèce d’animal de rente

Espèces d’animaux de rente dont les animaux sont enregistrés dans la
BDTA et dont les mouvements sont annoncés.

<div id="tbl-codelist-genus">

Tableau 3: Valeurs de la liste de codes Espèce d’animal de rente.

| Code | Nom | Description |
|:---|:---|:---|
| [`Cattle`](https://agriculture.ld.admin.ch/eCH-0309/1/genus/Cattle) | Bovins | Animaux de l’espèce bovine (*Bos*) et buffles d’Asie (*Bubalus bubalis*) |
| [`Equid`](https://agriculture.ld.admin.ch/eCH-0309/1/genus/Equid) | Équidés | Animaux de l’espèce équine (cheval, mulet, bardot, âne) |
| [`Goat`](https://agriculture.ld.admin.ch/eCH-0309/1/genus/Goat) | Caprins | Chèvres domestiques |
| [`Pig`](https://agriculture.ld.admin.ch/eCH-0309/1/genus/Pig) | Porcs | Porcs domestiques |
| [`Poultry`](https://agriculture.ld.admin.ch/eCH-0309/1/genus/Poultry) | Volaille | Volaille domestique, p. ex. poules, dindes, canards et oies |
| [`Sheep`](https://agriculture.ld.admin.ch/eCH-0309/1/genus/Sheep) | Ovins | Moutons domestiques |

</div>

## Espèce d’équidé

Classification des équidés en cheval, âne et les deux croisements mulet
et bardot.

<div id="tbl-codelist-equidspecies">

Tableau 4: Valeurs de la liste de codes Espèce d’équidé.

| Code | Nom | Description |
|:---|:---|:---|
| [`Donkey`](https://agriculture.ld.admin.ch/eCH-0309/1/equidspecies/Donkey) | Âne | Âne domestique (Equus asinus) |
| [`Hinny`](https://agriculture.ld.admin.ch/eCH-0309/1/equidspecies/Hinny) | Bardot | Croisement d’un étalon et d’une ânesse |
| [`Horse`](https://agriculture.ld.admin.ch/eCH-0309/1/equidspecies/Horse) | Cheval | Cheval domestique (Equus caballus) |
| [`Mule`](https://agriculture.ld.admin.ch/eCH-0309/1/equidspecies/Mule) | Mulet | Croisement d’un âne et d’une jument |

</div>

## Forme d’exploitation

Formes d’exploitation que peut avoir une unité locale dotée d’un numéro
BDTA.

<div id="tbl-codelist-farmtype">

Tableau 5: Valeurs de la liste de codes Forme d’exploitation.

| Code | Nom | Description |
|:---|:---|:---|
| [`0`](https://agriculture.ld.admin.ch/eCH-0309/1/farmtype/0) | Inconnu | Code de l’interface BDTA pour une forme d’exploitation inconnue |
| [`1`](https://agriculture.ld.admin.ch/eCH-0309/1/farmtype/1) | Exploitation à l’année | Exploitation au sens de l’art. 6 OTerm |
| [`2`](https://agriculture.ld.admin.ch/eCH-0309/1/farmtype/2) | Unité de production | Unité de production au sens de l’art. 6, al. 2, OTerm |
| [`4`](https://agriculture.ld.admin.ch/eCH-0309/1/farmtype/4) | Exploitation de pâturage communautaire | Exploitation de pâturages communautaires au sens de l’art. 8 OTerm |
| [`5`](https://agriculture.ld.admin.ch/eCH-0309/1/farmtype/5) | Exploitation d’estivage | Exploitation d’estivage au sens de l’art. 9 OTerm |
| [`6`](https://agriculture.ld.admin.ch/eCH-0309/1/farmtype/6) | Communauté d’exploitation | Communauté d’exploitation au sens de l’art. 10 OTerm |
| [`9`](https://agriculture.ld.admin.ch/eCH-0309/1/farmtype/9) | Entreprise de marchand de bétail disposant de locaux de stabulation et d’installations destinés à la détention d’animaux | Unité d’élevage au sens de l’art. 6, let. o, ch. 3, OFE |
| [`10`](https://agriculture.ld.admin.ch/eCH-0309/1/farmtype/10) | Troupeaux en transhumance | Unité d’élevage au sens de l’art. 6, let. o, ch. 2, OFE |
| [`11`](https://agriculture.ld.admin.ch/eCH-0309/1/farmtype/11) | Clinique vétérinaire | Unité d’élevage au sens de l’art. 6, let. o, ch. 3, OFE |
| [`12`](https://agriculture.ld.admin.ch/eCH-0309/1/farmtype/12) | Abattoir | Unité d’élevage au sens de l’art. 6, let. o, ch. 3, OFE |
| [`13`](https://agriculture.ld.admin.ch/eCH-0309/1/farmtype/13) | Marché de bétail, vente aux enchères de bétail, exposition de bétail et autre manifestation semblable | Unité d’élevage au sens de l’art. 6, let. o, ch. 4, OFE |
| [`14`](https://agriculture.ld.admin.ch/eCH-0309/1/farmtype/14) | Communauté partielle d’exploitation | Communauté partielle d’exploitation au sens de l’art. 12 OTerm |
| [`15`](https://agriculture.ld.admin.ch/eCH-0309/1/farmtype/15) | Unité d’élevage non commercial | Unité d’élevage au sens de l’art. 6, let. o, ch. 5, OFE |
| [`20`](https://agriculture.ld.admin.ch/eCH-0309/1/farmtype/20) | Unité d’élevage | Unité d’élevage au sens de l’art. 11 OTerm |

</div>

## Sexe

Sexe d’un animal individuel.

<div id="tbl-codelist-gender">

Tableau 6: Valeurs de la liste de codes Sexe.

| Code | Nom | Description |
|:---|:---|:---|
| [`Female`](https://agriculture.ld.admin.ch/eCH-0309/1/gender/Female) | Femelle | Animal femelle |
| [`Male`](https://agriculture.ld.admin.ch/eCH-0309/1/gender/Male) | Mâle | Animal mâle |

</div>

## Statut d’annonce de l’équidé

État des annonces concernant un équidé : un changement de lieu ou une
reprise de propriété est-il encore en attente.

<div id="tbl-codelist-equidnotificationstate">

Tableau 7: Valeurs de la liste de codes Statut d’annonce de l’équidé.

| Code | Nom | Description |
|:---|:---|:---|
| [`LocationChangeAndAcquisitionPending`](https://agriculture.ld.admin.ch/eCH-0309/1/equidnotificationstate/LocationChangeAndAcquisitionPending) | Changement de lieu et reprise de propriété en attente | Les annonces d’un changement de lieu et d’une reprise de propriété ne sont pas encore terminées |
| [`LocationChangePending`](https://agriculture.ld.admin.ch/eCH-0309/1/equidnotificationstate/LocationChangePending) | Changement de lieu en attente | L’annonce d’un changement de lieu n’est pas encore terminée |
| [`Ok`](https://agriculture.ld.admin.ch/eCH-0309/1/equidnotificationstate/Ok) | OK | Aucune annonce n’est en attente pour l’équidé |
| [`OwnershipAcquisitionPending`](https://agriculture.ld.admin.ch/eCH-0309/1/equidnotificationstate/OwnershipAcquisitionPending) | Reprise de propriété en attente | L’annonce d’une reprise de propriété n’est pas encore terminée |

</div>

## Statut de l’historique de l’animal

Statut de l’historique d’un animal individuel à la date de la requête.
Non pertinent pour les équidés.

<div id="tbl-codelist-animalhistorystate">

Tableau 8: Valeurs de la liste de codes Statut de l’historique de
l’animal.

| Code | Nom | Description |
|:---|:---|:---|
| [`Lost`](https://agriculture.ld.admin.ch/eCH-0309/1/animalhistorystate/Lost) | Disparu | On ignore où se trouve l’animal |
| [`NotDefined`](https://agriculture.ld.admin.ch/eCH-0309/1/animalhistorystate/NotDefined) | Non défini | Aucun statut n’est défini pour l’historique de l’animal |
| [`NotOk`](https://agriculture.ld.admin.ch/eCH-0309/1/animalhistorystate/NotOk) | Erroné | L’historique de l’animal contient des erreurs ou des lacunes |
| [`Ok`](https://agriculture.ld.admin.ch/eCH-0309/1/animalhistorystate/Ok) | OK | L’historique de l’animal est complet et correct |
| [`TemporaryOk`](https://agriculture.ld.admin.ch/eCH-0309/1/animalhistorystate/TemporaryOk) | Provisoirement OK | L’historique de l’animal est provisoirement considéré comme correct |

</div>

## Type d’utilisation (bovins, ovins, caprins)

Type d’utilisation des bovins, ovins et caprins.

<div id="tbl-codelist-animaltypeofuse">

Tableau 9: Valeurs de la liste de codes Type d’utilisation (bovins,
ovins, caprins).

| Code | Nom | Description |
|:---|:---|:---|
| [`Milk`](https://agriculture.ld.admin.ch/eCH-0309/1/animaltypeofuse/Milk) | Lait | Vaches, brebis et chèvres laitières |
| [`Other`](https://agriculture.ld.admin.ch/eCH-0309/1/animaltypeofuse/Other) | Autre | Toute utilisation autre que la production laitière, p. ex. la production de viande |

</div>

## Type d’utilisation (équidés)

Type d’utilisation d’un équidé ; il détermine si l’équidé peut être
abattu pour la production de denrées alimentaires.

<div id="tbl-codelist-equidtypeofusage">

Tableau 10: Valeurs de la liste de codes Type d’utilisation (équidés).

| Code | Nom | Description |
|:---|:---|:---|
| [`CompanionAnimal`](https://agriculture.ld.admin.ch/eCH-0309/1/equidtypeofusage/CompanionAnimal) | Animal de compagnie | Équidé qui ne peut pas être abattu pour la production de denrées alimentaires |
| [`FarmAnimal`](https://agriculture.ld.admin.ch/eCH-0309/1/equidtypeofusage/FarmAnimal) | Animal de rente | Équidé qui peut être abattu pour la production de denrées alimentaires |

</div>

## Type de mouvement

Type d’une annonce concernant un animal individuel, p. ex. un mouvement,
une naissance ou un abattage.

<div id="tbl-codelist-notificationtype">

Tableau 11: Valeurs de la liste de codes Type de mouvement.

| Code | Nom | Description |
|:---|:---|:---|
| [`Arrival`](https://agriculture.ld.admin.ch/eCH-0309/1/notificationtype/Arrival) | Entrée | Pas pour les équidés |
| [`Birth`](https://agriculture.ld.admin.ch/eCH-0309/1/notificationtype/Birth) | Naissance | Naissance d’un animal vivant |
| [`DayStay`](https://agriculture.ld.admin.ch/eCH-0309/1/notificationtype/DayStay) | Séjour à la journée | Pas pour les équidés |
| [`DeathBirth`](https://agriculture.ld.admin.ch/eCH-0309/1/notificationtype/DeathBirth) | Mortinaissance | Pas pour les équidés |
| [`Deceased`](https://agriculture.ld.admin.ch/eCH-0309/1/notificationtype/Deceased) | Mort | Pour les équidés : euthanasie |
| [`Export`](https://agriculture.ld.admin.ch/eCH-0309/1/notificationtype/Export) | Exportation | Pour les équidés : changement de lieu de détention vers l’étranger |
| [`FirstRegistration`](https://agriculture.ld.admin.ch/eCH-0309/1/notificationtype/FirstRegistration) | Premier enregistrement | Uniquement pour les ovins et les caprins |
| [`Import`](https://agriculture.ld.admin.ch/eCH-0309/1/notificationtype/Import) | Importation | Importation d’un animal en provenance de l’étranger |
| [`ImportAfterExport`](https://agriculture.ld.admin.ch/eCH-0309/1/notificationtype/ImportAfterExport) | Importation après exportation | Pas pour les équidés |
| [`Leaving`](https://agriculture.ld.admin.ch/eCH-0309/1/notificationtype/Leaving) | Sortie | Pas pour les équidés |
| [`LocationChange`](https://agriculture.ld.admin.ch/eCH-0309/1/notificationtype/LocationChange) | Changement de lieu | Uniquement pour les équidés |
| [`OnFarmSlaughter`](https://agriculture.ld.admin.ch/eCH-0309/1/notificationtype/OnFarmSlaughter) | Abattage à la ferme | Pas pour les équidés |
| [`Slaughter`](https://agriculture.ld.admin.ch/eCH-0309/1/notificationtype/Slaughter) | Abattage | Abattage dans un abattoir |

</div>

# Considérations de sécurité

Informations sur les bases légales expressément déterminantes ou
remarque indiquant que les bases légales pertinentes doivent être
respectées lors de la mise en œuvre.

# Clause de non-responsabilité

Les standards eCH que l’association eCH met gratuitement à la
disposition de l’utilisateur ou qui font référence à eCH n’ont que le
statut de recommandations. L’association eCH décline toute
responsabilité pour les décisions ou mesures prises par l’utilisateur
sur la base de ces documents. Il incombe à l’utilisateur de vérifier
lui-même les documents avant de les utiliser et, si nécessaire, de
demander des conseils professionnels. Les standards eCH ne peuvent et ne
doivent pas remplacer les conseils techniques, organisationnels ou
juridiques dans un cas individuel.

Les documents, procédures, méthodes, produits et standards auxquels il
est fait référence dans les standards eCH sont potentiellement protégés
par des droits de marque, d’auteur ou de brevet. Il est de la
responsabilité exclusive de l’utilisateur d’obtenir les licences
nécessaires auprès des ayants droit et/ou des organisations.

Bien que l’association eCH ait apporté le soin nécessaire à
l’élaboration des standards eCH, elle ne peut garantir ni assurer que
les informations et documents fournis sont actuels, complets, exacts ou
exempts d’erreurs. eCH se réserve le droit de modifier le contenu de ses
standards à tout moment et sans préavis.

Toute responsabilité pour les dommages causés par l’utilisation des
standards eCH par l’utilisateur est exclue dans les limites autorisées
par la loi.

# Droits d’auteur

Les personnes qui élaborent les standards eCH restent propriétaires de
leurs droits de propriété intellectuelle. Ces personnes s’engagent
toutefois à mettre leurs droits de propriété intellectuelle ou d’autres
droits sur des droits de propriété intellectuelle de tiers, dans la
mesure du possible, à la disposition des groupes d’experts concernés et
de l’association eCH, et ce gratuitement et pour une utilisation ainsi
qu’un développement ultérieur illimités dans le cadre du but de
l’association.

Les standards élaborés par les groupes d’experts peuvent être utilisés,
diffusés et développés gratuitement et de manière illimitée en
mentionnant le nom de l’auteur respectif d’eCH.

Les standards eCH sont entièrement documentés et libres de toute
restriction de droit de licence et/ou de brevet. La documentation
correspondante peut être demandée gratuitement. Ces dispositions ne
s’appliquent toutefois qu’aux standards élaborés par eCH, et non aux
standards ou produits de tiers qui font référence aux standards eCH. Les
standards contiennent les références correspondantes aux droits de
tiers.

# Annexe A - Références

<div id="refs" class="references csl-bib-body">

<div id="ref-blw-agate" class="csl-entry">

<span class="csl-left-margin">\[Agate\]
</span><span class="csl-right-inline">Bundesamt für Landwirtschaft
(BLW): *agate.ch – der Online-Schalter für die Landwirtschaft*. URL
<https://www.blw.admin.ch/blw/de/home/politik/datenmanagement/agate.html>. -
consulté 2026-10-30</span>

</div>

<div id="ref-blw-agrarumweltmonitoring" class="csl-entry">

<span class="csl-left-margin">\[Agrarumweltmonitoring\]
</span><span class="csl-right-inline">Bundesamt für Landwirtschaft
(BLW): *Agrarumweltmonitoring*. URL
<https://www.blw.admin.ch/de/agrarumweltmonitoring>. - consulté
2026-10-30</span>

</div>

<div id="ref-sbv-agristat" class="csl-entry">

<span class="csl-left-margin">\[Agristat\]
</span><span class="csl-right-inline">Schweizer Bauernverband (SBV):
*Agristat – Statistik der Schweizer Landwirtschaft*. URL
<https://www.sbv-usp.ch/de/services/agristat-statistik-der-schweizer-landwirtschaft>. -
consulté 2026-10-30</span>

</div>

<div id="ref-animaltracing-openapi" class="csl-entry">

<span class="csl-left-margin">\[AnimalTracing openAPI\]
</span><span class="csl-right-inline">Identitas AG: *TVD API Gateway
Animal Tracing*. URL
<https://test-01-tvd-api-at.identitas.ch/open-api/v1.0>. - consulté
2026-11-04</span>

</div>

<div id="ref-bundesrat2015bse" class="csl-entry">

<span class="csl-left-margin">\[Bundesrat 2015\]
</span><span class="csl-right-inline">Der Bundesrat: *Erfolg nach 25
Jahren BSE-Bekämpfung*. URL <https://www.admin.ch/de/nsb?id=57438>. -
consulté 2026-10-30</span>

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
consulté 2026-10-30. — EUR-Lex – Zusammenfassungen der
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
<https://www.identitas.ch/produkte/labelbase>. - consulté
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
<https://www.proviande.ch/de/herkunft>. - consulté 2026-10-30</span>

</div>

<div id="ref-bfs-stru" class="csl-entry">

<span class="csl-left-margin">\[STRU\]
</span><span class="csl-right-inline">Bundesamt für Statistik (BFS):
*Landwirtschaftliche Strukturerhebung*. URL
<https://www.bfs.admin.ch/bfs/de/home/statistiken/land-forstwirtschaft/erhebungen/stru.html>. -
consulté 2026-10-30</span>

</div>

<div id="ref-identitas-tierstatistik" class="csl-entry">

<span class="csl-left-margin">\[Tierstatistik\]
</span><span class="csl-right-inline">Identitas AG: *Tierstatistik*. URL
<https://tierstatistik.identitas.ch>. - consulté 2026-10-30</span>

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

# Annexe B - Collaboration et Vérification

<div id="tbl-authors">

Tableau 12: Auteurs et révision

| Nom | Organisation |
|:---|:---|
| Jaquelino Barbosa | Qualitas AG |
| Florian Frauchiger | Bureau TIC pour l’ASVC |
| Daniela Hadorn Schneider | Office fédéral de la sécurité alimentaire et des affaires vétérinaires |
| David Joller | Identitas SA |
| Christoph Keller | ASVC |
| Damian Oswald | Office fédéral de l’agriculture |
| Matthieu Perthuis | GS1 Switzerland |
| Sara Schärrer | Office fédéral de la sécurité alimentaire et des affaires vétérinaires |
| Domenic Schneider | GS1 Switzerland |
| Heinzpeter Schwermer | Office fédéral de la sécurité alimentaire et des affaires vétérinaires |
| Lea Stauber | Office fédéral de l’agriculture |
| Christian Wilda | Office fédéral de l’agriculture |

</div>

# Annexe C - Abréviations et glossaire

<div id="tbl-glossary">

Tableau 13: Glossaire de l’eCH-0309

<table>
<colgroup>
<col style="width: 35%" />
<col style="width: 65%" />
</colgroup>
<thead>
<tr>
<th style="text-align: left;">Terme</th>
<th style="text-align: left;">Description</th>
</tr>
</thead>
<tbody>
<tr>
<td style="text-align: left;"><strong>Banque de données sur le trafic
des animaux</strong> (BDTA)</td>
<td style="text-align: left;">La banque de données sur le trafic des
animaux (BDTA) constitue la base de la traçabilité des animaux qui y
sont enregistrés (<a
href="https://www.identitas.ch/fr/produits/bdta">identitas.ch</a>).</td>
</tr>
<tr>
<td style="text-align: left;"><strong>Dermatose nodulaire
contagieuse</strong> (DNC)</td>
<td style="text-align: left;">Épizootie hautement contagieuse,
mentionnée dans l’OFE comme «dermatose nodulaire contagieuse (lumpy skin
disease)» (OFE, art. 2).</td>
</tr>
<tr>
<td style="text-align: left;"><strong>Diarrhée virale bovine</strong>
(BVD)</td>
<td style="text-align: left;">Épizootie à éradiquer (OFE, art. 3). La
BDTA reprend le statut BVD des animaux et des unités d’élevage du
système d’information pour les données d’exécution du service
vétérinaire public (OId-BDTA, art. 12, let. b, ch. 1).</td>
</tr>
<tr>
<td style="text-align: left;"><strong>Encéphalopathie spongiforme
bovine</strong> (ESB)</td>
<td style="text-align: left;">Épizootie à éradiquer (OFE, art. 3).</td>
</tr>
<tr>
<td style="text-align: left;"><strong>Exploitant</strong></td>
<td style="text-align: left;">Une personne physique ou morale, ou une
société de personnes, qui gère une exploitation pour son compte et à ses
risques et périls, et en assume ainsi le risque commercial (OTerm, art.
2, al. 1).</td>
</tr>
<tr>
<td style="text-align: left;"><strong>Exploitation de
référence</strong></td>
<td style="text-align: left;">Pour les bovins, une exploitation de
référence peut être enregistrée afin de représenter l’appartenance des
animaux à une unité d’élevage lorsqu’un animal se trouve sur une autre
unité locale.</td>
</tr>
<tr>
<td style="text-align: left;"><strong>Identificateur fédéral de
bâtiment</strong> (EGID)</td>
<td style="text-align: left;"></td>
</tr>
<tr>
<td style="text-align: left;"><strong>Interface de programmation
d’application</strong> (API)</td>
<td style="text-align: left;">Une interface technique par laquelle des
programmes échangent des données avec un autre système, p. ex.
l’interface AnimalTracing de la BDTA.</td>
</tr>
<tr>
<td style="text-align: left;"><strong>Internationalized Resource
Identifier</strong> (IRI)</td>
<td style="text-align: left;">Une chaîne de caractères Unicode conforme
à la syntaxe définie dans la RFC 3987 (<a
href="https://www.w3.org/TR/rdf11-concepts/">RDF 1.1 Concepts</a>).</td>
</tr>
<tr>
<td style="text-align: left;"><strong>Linked Data Service</strong>
(LINDAS)</td>
<td style="text-align: left;">LINDAS permet aux administrations
publiques de publier leurs données sous forme de graphes de
connaissances. LINDAS est exploité par les Archives fédérales suisses
(<a href="https://lindas.admin.ch/">lindas.admin.ch</a>).</td>
</tr>
<tr>
<td style="text-align: left;"><strong>Numéro d’identification des
entreprises</strong> (IDE)</td>
<td style="text-align: left;">Le numéro d’identification des entreprises
(IDE) identifie chaque entreprise active en Suisse (<a
href="https://www.bfs.admin.ch/de/unternehmensidentifikation-uid">bfs.admin.ch</a>).</td>
</tr>
<tr>
<td style="text-align: left;"><strong>Office fédéral de
l’agriculture</strong> (OFAG)</td>
<td style="text-align: left;"></td>
</tr>
<tr>
<td style="text-align: left;"><strong>Office fédéral de la
statistique</strong> (OFS)</td>
<td style="text-align: left;"></td>
</tr>
<tr>
<td style="text-align: left;"><strong>Ordonnance concernant les
sous-produits animaux</strong> (VTNP)</td>
<td style="text-align: left;">Ordonnance concernant les sous-produits
animaux (<a href="https://www.fedlex.admin.ch/eli/cc/2011/372/fr">RS
916.441.22</a>). La figure 1 utilise l’abréviation allemande.</td>
</tr>
<tr>
<td style="text-align: left;"><strong>Ordonnance relative à Identitas SA
et à la banque de données sur le trafic des animaux</strong>
(OId-BDTA)</td>
<td style="text-align: left;"><a
href="https://www.fedlex.admin.ch/eli/cc/2021/751/fr">RS
916.404.1</a></td>
</tr>
<tr>
<td style="text-align: left;"><strong>Ordonnance sur la terminologie
agricole</strong> (OTerm)</td>
<td style="text-align: left;">Ordonnance sur la terminologie agricole et
la reconnaissance des formes d’exploitation (<a
href="https://www.fedlex.admin.ch/eli/cc/1999/13/fr">RS
910.91</a>).</td>
</tr>
<tr>
<td style="text-align: left;"><strong>Ordonnance sur les
épizooties</strong> (OFE)</td>
<td style="text-align: left;"><a
href="https://www.fedlex.admin.ch/eli/cc/1995/3716_3716_3716/fr">RS
916.401</a></td>
</tr>
<tr>
<td style="text-align: left;"><strong>Personne déclarante</strong></td>
<td style="text-align: left;">La personne ou les personnes qui
effectuent les annonces pour une unité d’élevage ou pour un propriétaire
d’équidés.</td>
</tr>
<tr>
<td style="text-align: left;"><strong>Registre des entreprises et des
établissements</strong> (REE)</td>
<td style="text-align: left;">Le registre des entreprises et des
établissements (REE) comprend toutes les entreprises et tous les
établissements actifs en Suisse (<a
href="https://www.bfs.admin.ch/de/unternehmensregister-bur">bfs.admin.ch</a>).</td>
</tr>
<tr>
<td style="text-align: left;"><strong>Resource Description
Framework</strong> (RDF)</td>
<td style="text-align: left;">Un cadre pour représenter des informations
sur le Web (<a href="https://www.w3.org/TR/rdf11-concepts/">RDF 1.1
Concepts</a>).</td>
</tr>
<tr>
<td style="text-align: left;"><strong>Système d’information sur la
politique agricole</strong> (SIPA)</td>
<td style="text-align: left;">Système d’information pour les données sur
les exploitations, les structures et les contributions (<a
href="https://www.blw.admin.ch/de/anwendung-agis">OFAG</a>).</td>
</tr>
<tr>
<td style="text-align: left;"><strong>Triplet</strong></td>
<td style="text-align: left;"><p>Un triplet RDF se compose de trois
éléments : le sujet, le prédicat et l’objet (<a
href="https://www.w3.org/TR/rdf11-concepts/">RDF 1.1 Concepts</a>).</p>
<p><em>Terme générique</em>: Resource Description Framework</p></td>
</tr>
<tr>
<td style="text-align: left;"><strong>Unified Modeling Language</strong>
(UML)</td>
<td style="text-align: left;">Un langage graphique normalisé pour
représenter des modèles de données et des logiciels, p. ex. dans des
diagrammes de classes.</td>
</tr>
<tr>
<td style="text-align: left;"><strong>Unité d’élevage</strong></td>
<td style="text-align: left;">Unité d’élevage au sens de l’art. 6, let.
o, OFE : unités d’élevage agricoles au sens de l’art. 11 OTerm,
troupeaux en transhumance, entreprises de marchand de bétail disposant
de locaux de stabulation et d’installations destinés à la détention
d’animaux, cliniques vétérinaires, abattoirs, marchés de bétail, ventes
aux enchères de bétail, expositions de bétail et autres manifestations
semblables, animaux détenus à titre non commercial, exploitations
aquacoles (OId-BDTA, art. 2, let. b).</td>
</tr>
<tr>
<td style="text-align: left;"><strong>Unité de gros bétail</strong>
(GVE)</td>
<td style="text-align: left;">Unité dans laquelle les animaux de rente
des diverses catégories sont convertis à l’aide des coefficients fixés à
l’annexe de l’OTerm (OTerm, art. 27, al. 1). La figure 1 utilise
l’abréviation allemande.</td>
</tr>
<tr>
<td style="text-align: left;"><strong>Universal Equine Life
Number</strong> (UELN)</td>
<td style="text-align: left;">Numéro d’identification d’un équidé
(OId-BDTA, art. 2, let. c, ch. 2).</td>
</tr>
</tbody>
</table>

</div>

# Annexe D - Correspondance avec l’interface de la BDTA

Le <a href="#tbl-animaltracing-attributes"
class="quarto-xref">tableau 14</a> indique, pour chaque classe et chaque
attribut du modèle de données, le champ correspondant de l’interface
openAPI AnimalTracing \[AnimalTracing openAPI\]. Pour une classe, le
schéma de l’interface est indiqué; pour un attribut, le champ sous la
forme `Schéma.champ`. Lorsqu’un attribut ne mentionne que le nom d’une
énumération, p. ex. `EnumGenus`, ses valeurs proviennent de cette
énumération. Lorsque les champs diffèrent selon l’espèce d’animal de
rente, ils sont tous indiqués. Un tiret signifie que l’interface openAPI
ne contient pas de champ correspondant. C’est le cas des notifications
de groupe pour les porcs et la volaille ainsi que des notifications
concernant les équidés. Celles-ci ne sont décrites que dans le service
web AnimalTracing (description technique de service v1.32.1).

<div id="tbl-animaltracing-attributes">

Tableau 14: Champs de l’interface de la BDTA auxquels correspondent les
classes et les attributs du modèle de données.

<table>
<colgroup>
<col style="width: 20%" />
<col style="width: 30%" />
<col style="width: 50%" />
</colgroup>
<thead>
<tr>
<th style="text-align: left;">Classe</th>
<th style="text-align: left;">Attribut</th>
<th style="text-align: left;">Champ de l’interface de la BDTA</th>
</tr>
</thead>
<tbody>
<tr>
<td style="text-align: left;"><a href="#sec-nodeshape-legalunit">Unité
juridique</a></td>
<td style="text-align: left;">(classe)</td>
<td
style="text-align: left;"><code>LegalUnitOrganisationResponse</code><br />
<code>LegalUnitPersonResponse</code></td>
</tr>
<tr>
<td style="text-align: left;"><a
href="#sec-nodeshape-animalkeeper">Détenteur d’animaux</a></td>
<td style="text-align: left;">(classe)</td>
<td style="text-align: left;"><code>FarmManagerV1Response</code><br />
<code>LegalUnitOrganisationResponse</code><br />
<code>LegalUnitPersonResponse</code></td>
</tr>
<tr>
<td style="text-align: left;"><a href="#sec-nodeshape-localunit">Unité
locale</a></td>
<td style="text-align: left;">(classe)</td>
<td style="text-align: left;"><code>FarmDataV1Response</code><br />
<code>LocalUnitOwnResponse</code><br />
<code>LocalUnitPublicResponse</code></td>
</tr>
<tr>
<td style="text-align: left;"></td>
<td style="text-align: left;">Détenteur d’animaux (<a
href="https://agriculture.ld.admin.ch/eCH-0309/1/animalKeeper">:animalKeeper</a>)</td>
<td
style="text-align: left;"><code>LocalUnitOwnResponse.mainUid</code></td>
</tr>
<tr>
<td style="text-align: left;"></td>
<td style="text-align: left;">Numéro BDTA (<a
href="https://agriculture.ld.admin.ch/eCH-0309/1/tvdNumber">:tvdNumber</a>)</td>
<td
style="text-align: left;"><code>FarmDataV1Response.atdNumber</code><br />
<code>LocalUnitOwnResponse.atdNumber</code></td>
</tr>
<tr>
<td style="text-align: left;"></td>
<td style="text-align: left;">Forme d’exploitation (<a
href="https://agriculture.ld.admin.ch/eCH-0309/1/farmType">:farmType</a>)</td>
<td
style="text-align: left;"><code>FarmDataV1Response.farmType</code><br />
<code>LocalUnitResponse.farmType</code></td>
</tr>
<tr>
<td style="text-align: left;"></td>
<td style="text-align: left;">Statut BVD (<a
href="https://agriculture.ld.admin.ch/eCH-0309/1/bvdState">:bvdState</a>)</td>
<td style="text-align: left;"><code>BvdState</code></td>
</tr>
<tr>
<td style="text-align: left;"></td>
<td style="text-align: left;">Statut piétin (<a
href="https://agriculture.ld.admin.ch/eCH-0309/1/footRotState">:footRotState</a>)</td>
<td style="text-align: left;"><code>FootRotState</code></td>
</tr>
<tr>
<td style="text-align: left;"><a href="#sec-nodeshape-animal">Animal
individuel</a></td>
<td style="text-align: left;">(classe)</td>
<td style="text-align: left;"><code>CattleDetailV1Response</code><br />
<code>EquidDetailsV1EquidResponse</code><br />
<code>GoatDetailV1Response</code><br />
<code>SheepDetailV1Response</code></td>
</tr>
<tr>
<td style="text-align: left;"></td>
<td style="text-align: left;">Mère (<a
href="https://agriculture.ld.admin.ch/eCH-0309/1/mother">:mother</a>)</td>
<td
style="text-align: left;"><code>CattleDetailV1ParentageResponse.motherEartagNumber</code><br />
<code>EquidDetailsParentageResponse.motherUeln</code><br />
<code>GoatDetailV1ParentageResponse.motherEartagNumber</code><br />
<code>SheepDetailV1ParentageResponse.motherEartagNumber</code></td>
</tr>
<tr>
<td style="text-align: left;"></td>
<td style="text-align: left;">Emplacement actuel (<a
href="https://agriculture.ld.admin.ch/eCH-0309/1/currentLocalUnit">:currentLocalUnit</a>)</td>
<td
style="text-align: left;"><code>CattleDetailV1LocationResponse.currentLocalUnitLocalId</code><br />
<code>EquidOwnershipListV1EquidResponse.currentFarm</code><br />
<code>GoatDetailV1LocationResponse.currentLocalUnitLocalId</code><br />
<code>SheepDetailV1LocationResponse.currentLocalUnitLocalId</code></td>
</tr>
<tr>
<td style="text-align: left;"></td>
<td style="text-align: left;">Identifiant (<a
href="https://agriculture.ld.admin.ch/eCH-0309/1/identifier">:identifier</a>)</td>
<td
style="text-align: left;"><code>CattleDetailV1Response.eartagNumber</code><br />
<code>EquidDetailsV1EquidResponse.ueln</code><br />
<code>GoatDetailV1Response.eartagNumber</code><br />
<code>SheepDetailV1Response.eartagNumber</code></td>
</tr>
<tr>
<td style="text-align: left;"></td>
<td style="text-align: left;">Espèce d’animal de rente (<a
href="https://agriculture.ld.admin.ch/eCH-0309/1/genus">:genus</a>)</td>
<td style="text-align: left;"><code>EnumGenus</code></td>
</tr>
<tr>
<td style="text-align: left;"></td>
<td style="text-align: left;">Sexe (<a
href="https://agriculture.ld.admin.ch/eCH-0309/1/gender">:gender</a>)</td>
<td style="text-align: left;"><code>EnumGender</code></td>
</tr>
<tr>
<td style="text-align: left;"></td>
<td style="text-align: left;">Date de naissance (<a
href="https://agriculture.ld.admin.ch/eCH-0309/1/dateOfBirth">:dateOfBirth</a>)</td>
<td
style="text-align: left;"><code>CattleDetailV1Response.dateOfBirth</code><br />
<code>EquidDetailsV1EquidResponse.dateOfBirth</code><br />
<code>GoatDetailV1Response.dateOfBirth</code><br />
<code>SheepDetailV1Response.dateOfBirth</code></td>
</tr>
<tr>
<td style="text-align: left;"></td>
<td style="text-align: left;">Date de mort (<a
href="https://agriculture.ld.admin.ch/eCH-0309/1/dateOfDeath">:dateOfDeath</a>)</td>
<td
style="text-align: left;"><code>CattleDetailV1Response.dateOfDeath</code><br />
<code>EquidDetailsV1EquidResponse.dateOfDeath</code><br />
<code>GoatDetailV1Response.dateOfDeath</code><br />
<code>SheepDetailV1Response.dateOfDeath</code></td>
</tr>
<tr>
<td style="text-align: left;"></td>
<td style="text-align: left;">Castré (<a
href="https://agriculture.ld.admin.ch/eCH-0309/1/castrated">:castrated</a>)</td>
<td
style="text-align: left;"><code>CattleDetailV1Response.isCastrated</code><br />
<code>EquidDetailsV1EquidResponse.isCastrated</code></td>
</tr>
<tr>
<td style="text-align: left;"></td>
<td style="text-align: left;">Nom (<a
href="https://agriculture.ld.admin.ch/eCH-0309/1/name">:name</a>)</td>
<td
style="text-align: left;"><code>CattleDetailV1Response.name</code><br />
<code>EquidDetailsV1EquidResponse.name</code><br />
<code>GoatDetailV1Response.name</code><br />
<code>SheepDetailV1Response.name</code></td>
</tr>
<tr>
<td style="text-align: left;"></td>
<td style="text-align: left;">Race (<a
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
<td style="text-align: left;">(classe)</td>
<td style="text-align: left;"><code>CattleDetailV1Response</code><br />
<code>GoatDetailV1Response</code><br />
<code>SheepDetailV1Response</code></td>
</tr>
<tr>
<td style="text-align: left;"></td>
<td style="text-align: left;">Père (<a
href="https://agriculture.ld.admin.ch/eCH-0309/1/father">:father</a>)</td>
<td
style="text-align: left;"><code>CattleDetailV1ParentageResponse.fatherEartagNumber</code><br />
<code>GoatDetailV1ParentageResponse.fatherEartagNumber</code><br />
<code>SheepDetailV1ParentageResponse.fatherEartagNumber</code></td>
</tr>
<tr>
<td style="text-align: left;"></td>
<td style="text-align: left;">Espèce d’animal de rente (<a
href="https://agriculture.ld.admin.ch/eCH-0309/1/genus">:genus</a>)</td>
<td style="text-align: left;"><code>EnumGenus</code></td>
</tr>
<tr>
<td style="text-align: left;"></td>
<td style="text-align: left;">Statut de l’historique de l’animal (<a
href="https://agriculture.ld.admin.ch/eCH-0309/1/historyState">:historyState</a>)</td>
<td style="text-align: left;"><code>EnumAnimalHistoryState</code></td>
</tr>
<tr>
<td style="text-align: left;"></td>
<td style="text-align: left;">Type d’utilisation (<a
href="https://agriculture.ld.admin.ch/eCH-0309/1/typeOfUse">:typeOfUse</a>)</td>
<td style="text-align: left;"><code>EnumAnimalTypeOfUse</code></td>
</tr>
<tr>
<td style="text-align: left;"></td>
<td style="text-align: left;">Statut de vaccination DNC (<a
href="https://agriculture.ld.admin.ch/eCH-0309/1/lsdVaccinationState">:lsdVaccinationState</a>)</td>
<td style="text-align: left;"><code>EnumCattleLsdState</code></td>
</tr>
<tr>
<td style="text-align: left;"></td>
<td style="text-align: left;">Date de vaccination DNC (<a
href="https://agriculture.ld.admin.ch/eCH-0309/1/lsdVaccinationDate">:lsdVaccinationDate</a>)</td>
<td
style="text-align: left;"><code>CattleDetailV1DiseasesResponse.lsdVaccinationDate</code></td>
</tr>
<tr>
<td style="text-align: left;"><a
href="#sec-nodeshape-equid">Équidé</a></td>
<td style="text-align: left;">(classe)</td>
<td
style="text-align: left;"><code>EquidDetailsEquidResponse</code><br />
<code>EquidDetailsPublicEquidResponse</code></td>
</tr>
<tr>
<td style="text-align: left;"></td>
<td style="text-align: left;">Propriétaire (<a
href="https://agriculture.ld.admin.ch/eCH-0309/1/owner">:owner</a>)</td>
<td
style="text-align: left;"><code>EquidDetailsOwnerResponse.uid</code><br />
<code>EquidOwnershipListV1LegalUnitResponse.uid</code></td>
</tr>
<tr>
<td style="text-align: left;"></td>
<td style="text-align: left;">Mère génétique (<a
href="https://agriculture.ld.admin.ch/eCH-0309/1/geneticMother">:geneticMother</a>)</td>
<td
style="text-align: left;"><code>EquidDetailsParentageResponse.geneticMotherUeln</code></td>
</tr>
<tr>
<td style="text-align: left;"></td>
<td style="text-align: left;">Espèce d’animal de rente (<a
href="https://agriculture.ld.admin.ch/eCH-0309/1/genus">:genus</a>)</td>
<td style="text-align: left;"><code>EnumGenus</code></td>
</tr>
<tr>
<td style="text-align: left;"></td>
<td style="text-align: left;">Catégorie de taille (<a
href="https://agriculture.ld.admin.ch/eCH-0309/1/withersClass">:withersClass</a>)</td>
<td style="text-align: left;"><code>EnumEquidWithersClass</code></td>
</tr>
<tr>
<td style="text-align: left;"></td>
<td style="text-align: left;">Statut d’annonce (<a
href="https://agriculture.ld.admin.ch/eCH-0309/1/notificationState">:notificationState</a>)</td>
<td
style="text-align: left;"><code>EnumEquidNotificationState</code></td>
</tr>
<tr>
<td style="text-align: left;"></td>
<td style="text-align: left;">Type d’utilisation (<a
href="https://agriculture.ld.admin.ch/eCH-0309/1/typeOfEquidUsage">:typeOfEquidUsage</a>)</td>
<td style="text-align: left;"><code>EquidTypeOfUsage</code></td>
</tr>
<tr>
<td style="text-align: left;"></td>
<td style="text-align: left;">Espèce d’équidé (<a
href="https://agriculture.ld.admin.ch/eCH-0309/1/species">:species</a>)</td>
<td style="text-align: left;"><code>EquidSpecies</code></td>
</tr>
<tr>
<td style="text-align: left;"></td>
<td style="text-align: left;">Numéro de puce électronique (<a
href="https://agriculture.ld.admin.ch/eCH-0309/1/microchipNumber">:microchipNumber</a>)</td>
<td
style="text-align: left;"><code>EquidDetailsV1EquidResponse.microchipNumber</code></td>
</tr>
<tr>
<td style="text-align: left;"></td>
<td style="text-align: left;">Lieu de naissance (<a
href="https://agriculture.ld.admin.ch/eCH-0309/1/placeOfBirth">:placeOfBirth</a>)</td>
<td
style="text-align: left;"><code>EquidDetailsV1EquidResponse.placeOfBirth</code></td>
</tr>
<tr>
<td style="text-align: left;"><a
href="#sec-nodeshape-animalnotification">Notification d’animal
individuel</a></td>
<td style="text-align: left;">(classe)</td>
<td
style="text-align: left;"><code>CattleDetailV1NotificationResponse</code><br />
<code>GoatDetailV1NotificationResponse</code><br />
<code>SheepDetailV1NotificationResponse</code></td>
</tr>
<tr>
<td style="text-align: left;"></td>
<td style="text-align: left;">Animal individuel (<a
href="https://agriculture.ld.admin.ch/eCH-0309/1/animal">:animal</a>)</td>
<td
style="text-align: left;"><code>CattleDetailV1Response.eartagNumber</code><br />
<code>GoatDetailV1Response.eartagNumber</code><br />
<code>SheepDetailV1Response.eartagNumber</code></td>
</tr>
<tr>
<td style="text-align: left;"></td>
<td style="text-align: left;">Unité locale (<a
href="https://agriculture.ld.admin.ch/eCH-0309/1/localUnit">:localUnit</a>)</td>
<td
style="text-align: left;"><code>CattleDetailV1NotificationResponse.localId</code><br />
<code>GoatDetailV1NotificationResponse.localId</code><br />
<code>SheepDetailV1NotificationResponse.localId</code></td>
</tr>
<tr>
<td style="text-align: left;"></td>
<td style="text-align: left;">Provenance (<a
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
<td style="text-align: left;">Propriétaire (<a
href="https://agriculture.ld.admin.ch/eCH-0309/1/owner">:owner</a>)</td>
<td style="text-align: left;">–</td>
</tr>
<tr>
<td style="text-align: left;"></td>
<td style="text-align: left;">Espèce d’animal de rente (<a
href="https://agriculture.ld.admin.ch/eCH-0309/1/genus">:genus</a>)</td>
<td style="text-align: left;"><code>EnumGenus</code></td>
</tr>
<tr>
<td style="text-align: left;"></td>
<td style="text-align: left;">Type de mouvement (<a
href="https://agriculture.ld.admin.ch/eCH-0309/1/notificationType">:notificationType</a>)</td>
<td
style="text-align: left;"><code>CattleDetailV1NotificationResponse.notificationType</code><br />
<code>GoatDetailV1NotificationResponse.notificationType</code><br />
<code>SheepDetailV1NotificationResponse.notificationType</code></td>
</tr>
<tr>
<td style="text-align: left;"></td>
<td style="text-align: left;">Date de l’événement (<a
href="https://agriculture.ld.admin.ch/eCH-0309/1/eventDate">:eventDate</a>)</td>
<td
style="text-align: left;"><code>CattleDetailV1NotificationResponse.eventDate</code><br />
<code>GoatDetailV1NotificationResponse.eventDate</code><br />
<code>SheepDetailV1NotificationResponse.eventDate</code></td>
</tr>
<tr>
<td style="text-align: left;"></td>
<td style="text-align: left;">Date d’annonce (<a
href="https://agriculture.ld.admin.ch/eCH-0309/1/notificationDate">:notificationDate</a>)</td>
<td
style="text-align: left;"><code>CattleDetailV1NotificationResponse.notificationDateTime</code><br />
<code>GoatDetailV1NotificationResponse.notificationDateTime</code><br />
<code>SheepDetailV1NotificationResponse.notificationDateTime</code></td>
</tr>
<tr>
<td style="text-align: left;"><a
href="#sec-nodeshape-groupnotification">Notification de groupe</a></td>
<td style="text-align: left;">(classe)</td>
<td style="text-align: left;">–</td>
</tr>
<tr>
<td style="text-align: left;"><a
href="#sec-nodeshape-stay">Séjour</a></td>
<td style="text-align: left;">(classe)</td>
<td
style="text-align: left;"><code>CattleDetailV1StaysResponse</code><br />
<code>EquidDetailsV1FarmHistoryResponse</code><br />
<code>GoatDetailV1StaysResponse</code><br />
<code>SheepDetailV1StaysResponse</code></td>
</tr>
<tr>
<td style="text-align: left;"></td>
<td style="text-align: left;">Animal individuel (<a
href="https://agriculture.ld.admin.ch/eCH-0309/1/animal">:animal</a>)</td>
<td
style="text-align: left;"><code>CattleDetailV1Response.eartagNumber</code><br />
<code>EquidDetailsV1EquidResponse.ueln</code><br />
<code>GoatDetailV1Response.eartagNumber</code><br />
<code>SheepDetailV1Response.eartagNumber</code></td>
</tr>
<tr>
<td style="text-align: left;"></td>
<td style="text-align: left;">Unité locale (<a
href="https://agriculture.ld.admin.ch/eCH-0309/1/localUnit">:localUnit</a>)</td>
<td
style="text-align: left;"><code>CattleDetailV1StaysResponse.stayLocalUnit</code><br />
<code>EquidDetailsV1FarmHistoryResponse.localId</code><br />
<code>GoatDetailV1StaysResponse.stayLocalUnit</code><br />
<code>SheepDetailV1StaysResponse.stayLocalUnit</code></td>
</tr>
<tr>
<td style="text-align: left;"></td>
<td style="text-align: left;">Date d’entrée (<a
href="https://agriculture.ld.admin.ch/eCH-0309/1/dateOfArrival">:dateOfArrival</a>)</td>
<td
style="text-align: left;"><code>CattleDetailV1StaysResponse.arrival</code><br />
<code>EquidDetailsV1FarmHistoryResponse.dateOfArrival</code><br />
<code>GoatDetailV1StaysResponse.arrival</code><br />
<code>SheepDetailV1StaysResponse.arrival</code></td>
</tr>
<tr>
<td style="text-align: left;"></td>
<td style="text-align: left;">Date de sortie (<a
href="https://agriculture.ld.admin.ch/eCH-0309/1/dateOfLeaving">:dateOfLeaving</a>)</td>
<td
style="text-align: left;"><code>CattleDetailV1StaysResponse.leaving</code><br />
<code>EquidDetailsV1FarmHistoryResponse.dateOfLeaving</code><br />
<code>GoatDetailV1StaysResponse.leaving</code><br />
<code>SheepDetailV1StaysResponse.leaving</code></td>
</tr>
<tr>
<td style="text-align: left;"></td>
<td style="text-align: left;">À l’étranger (<a
href="https://agriculture.ld.admin.ch/eCH-0309/1/abroad">:abroad</a>)</td>
<td
style="text-align: left;"><code>EquidDetailsV1FarmHistoryResponse.isAbroad</code></td>
</tr>
</tbody>
</table>

</div>

Pour les domaines de valeurs du
<a href="#tbl-animaltracing-enums" class="quarto-xref">tableau 15</a>,
le code d’une valeur est l’élément du même nom d’une énumération de
l’interface AnimalTracing de la BDTA.

Pour le type de mouvement, l’interface gère les types de mouvement par
espèce d’animal de rente dans des énumérations distinctes, en partie
sous d’autres noms. Le tableau suivant indique quels éléments de
l’interface correspondent à une valeur ; les valeurs sans équivalent ne
sont pas mentionnées.

<div id="tbl-animaltracing-enums">

Tableau 15: Énumérations de l’interface de la BDTA dont les domaines de
valeurs tirent leurs codes.

| Domaine de valeurs | Énumération de l’interface |
|:---|:---|
| [Catégorie de taille](#sec-codelist-equidwithersclass) | `EnumEquidWithersClass` |
| [Espèce d’animal de rente](#sec-codelist-genus) | `EnumGenus` |
| [Espèce d’équidé](#sec-codelist-equidspecies) | `EquidSpecies` |
| [Sexe](#sec-codelist-gender) | `EnumGender` |
| [Statut d’annonce de l’équidé](#sec-codelist-equidnotificationstate) | `EnumEquidNotificationState` |
| [Statut de l’historique de l’animal](#sec-codelist-animalhistorystate) | `EnumAnimalHistoryState` |
| [Type d’utilisation (bovins, ovins, caprins)](#sec-codelist-animaltypeofuse) | `EnumAnimalTypeOfUse` |
| [Type d’utilisation (équidés)](#sec-codelist-equidtypeofusage) | `EquidTypeOfUsage` |

</div>

<div id="tbl-animaltracing-codelist-notificationtype">

Tableau 16: Équivalents des valeurs du domaine de valeurs Type de
mouvement dans l’interface de la BDTA.

<table>
<colgroup>
<col style="width: 22%" />
<col style="width: 33%" />
<col style="width: 45%" />
</colgroup>
<thead>
<tr>
<th style="text-align: left;">Code</th>
<th style="text-align: left;">Nom</th>
<th style="text-align: left;">Interface de la BDTA</th>
</tr>
</thead>
<tbody>
<tr>
<td style="text-align: left;"><a
href="https://agriculture.ld.admin.ch/eCH-0309/1/notificationtype/Arrival"><code>Arrival</code></a></td>
<td style="text-align: left;">Entrée</td>
<td
style="text-align: left;"><code>EnumCattleNotificationType.Arrival</code><br />
<code>EnumGoatNotificationType.Arrival</code><br />
<code>EnumSheepNotificationType.Arrival</code></td>
</tr>
<tr>
<td style="text-align: left;"><a
href="https://agriculture.ld.admin.ch/eCH-0309/1/notificationtype/Birth"><code>Birth</code></a></td>
<td style="text-align: left;">Naissance</td>
<td
style="text-align: left;"><code>EnumCattleNotificationType.Birth</code><br />
<code>EnumGoatNotificationType.Birth</code><br />
<code>EnumSheepNotificationType.Birth</code></td>
</tr>
<tr>
<td style="text-align: left;"><a
href="https://agriculture.ld.admin.ch/eCH-0309/1/notificationtype/DeathBirth"><code>DeathBirth</code></a></td>
<td style="text-align: left;">Mortinaissance</td>
<td
style="text-align: left;"><code>EnumCattleNotificationType.DeathBirth</code><br />
<code>EnumGoatNotificationType.DeathBirth</code><br />
<code>EnumSheepNotificationType.DeathBirth</code></td>
</tr>
<tr>
<td style="text-align: left;"><a
href="https://agriculture.ld.admin.ch/eCH-0309/1/notificationtype/Deceased"><code>Deceased</code></a></td>
<td style="text-align: left;">Mort</td>
<td
style="text-align: left;"><code>EnumCattleNotificationType.Deceased</code><br />
<code>EnumGoatNotificationType.Deceased</code><br />
<code>EnumSheepNotificationType.Deceased</code></td>
</tr>
<tr>
<td style="text-align: left;"><a
href="https://agriculture.ld.admin.ch/eCH-0309/1/notificationtype/Export"><code>Export</code></a></td>
<td style="text-align: left;">Exportation</td>
<td
style="text-align: left;"><code>EnumCattleNotificationType.Export</code><br />
<code>EnumGoatNotificationType.Export</code><br />
<code>EnumSheepNotificationType.Export</code></td>
</tr>
<tr>
<td style="text-align: left;"><a
href="https://agriculture.ld.admin.ch/eCH-0309/1/notificationtype/FirstRegistration"><code>FirstRegistration</code></a></td>
<td style="text-align: left;">Premier enregistrement</td>
<td
style="text-align: left;"><code>EnumGoatNotificationType.FirstRegistration</code><br />
<code>EnumSheepNotificationType.FirstRegistration</code></td>
</tr>
<tr>
<td style="text-align: left;"><a
href="https://agriculture.ld.admin.ch/eCH-0309/1/notificationtype/Import"><code>Import</code></a></td>
<td style="text-align: left;">Importation</td>
<td
style="text-align: left;"><code>EnumCattleNotificationType.Import</code><br />
<code>EnumGoatNotificationType.Import</code><br />
<code>EnumSheepNotificationType.Import</code></td>
</tr>
<tr>
<td style="text-align: left;"><a
href="https://agriculture.ld.admin.ch/eCH-0309/1/notificationtype/Leaving"><code>Leaving</code></a></td>
<td style="text-align: left;">Sortie</td>
<td
style="text-align: left;"><code>EnumCattleNotificationType.Leaving</code><br />
<code>EnumGoatNotificationType.Leaving</code><br />
<code>EnumSheepNotificationType.Leaving</code></td>
</tr>
<tr>
<td style="text-align: left;"><a
href="https://agriculture.ld.admin.ch/eCH-0309/1/notificationtype/OnFarmSlaughter"><code>OnFarmSlaughter</code></a></td>
<td style="text-align: left;">Abattage à la ferme</td>
<td
style="text-align: left;"><code>EnumCattleNotificationType.YardSlaughter</code><br />
<code>EnumGoatNotificationType.OnFarmSlaughter</code><br />
<code>EnumSheepNotificationType.OnFarmSlaughter</code></td>
</tr>
<tr>
<td style="text-align: left;"><a
href="https://agriculture.ld.admin.ch/eCH-0309/1/notificationtype/Slaughter"><code>Slaughter</code></a></td>
<td style="text-align: left;">Abattage</td>
<td
style="text-align: left;"><code>EnumCattleNotificationType.Slaughtering</code><br />
<code>EnumGoatNotificationType.Slaughter</code><br />
<code>EnumSheepNotificationType.Slaughter</code></td>
</tr>
</tbody>
</table>

</div>

# Annexe E - Modifications par rapport à la version précédente

La version 1.0.0 est la première version du présent document. Il
n’existe donc pas de version précédente ni de modifications par rapport
à celle-ci. Les modifications futures par version seront consignées dans
les [releases sur
GitHub](https://github.com/blw-ofag-ufag/eCH-0309/releases).

# Annexe F - Table des illustrations

# Annexe G - Liste des tableaux
