# Puppenstube für FreeGEOS

Puppenstuben planen und bauen: Plan, Zuschnitt, Bauanleitung, Möbel,
Beleuchtung und Einkaufsliste. Enthält die Werkzeuge, Menüs und Leisten von
GeoDraw und dazu das Menü und die Leiste **Puppenstube**.

![Programm](bilder/programm.png)

[3D-Ansicht](bilder/3d.png) · [Seiten aus dem Bastelheft](bilder/heft.png) ·
[ganzes Beispielheft als PDF](fertig/Beispielheft.pdf) · [Symbole](icon/vorschau.png)

## Installation

`PUPPEN.GEO` aus dem Ordner `fertig` in den Ordner `WORLD` der
FreeGEOS-Installation kopieren, `MUSTERHA.000` (das *Musterhaus*) in den Ordner
`DOCUMENT`. `PUPPENEC.GEO` ist die Fehlerprüf-Version für das EC-System.

## In sechs Schritten zum Puppenhaus

1. *Puppenstube → Haus nach Maß* oder **Zimmer** mit der Maus aufziehen.
2. **Durchgang** und **Fenster**: auf ein Brett klicken.
3. **Möbel …**: Stück wählen, ins Zimmer klicken.
4. Lampen setzen, Stromquelle neben das Haus, dann **Verdrahten**.
5. **3D …** ansehen, **Prüfen …** aufrufen.
6. **Bastelheft …** ansehen und drucken.

## Das Bastelheft

| Kapitel | Inhalt |
|---|---|
| Titelblatt | 3D-Bild, Maße, Zimmer |
| Einkaufsliste | Platten, Tapete, Farbe, Möbelholz, Elektrik, Werkzeug, zum Abhaken |
| Zuschnitt | Teileliste, Öffnungen mit Lage, Zuschnittplan je Platte |
| Bauschritte | bis zu zwölf Schritte, die wichtigen mit Bild |
| Möbel | jedes Stück mit Bild, Teilen in cm und Tipp |
| Elektrik | Leitungsplan, Widerstände, Strom, Bohrliste |
| Prüfung | Zimmerhöhe, Plattengröße, Möbel in Wänden, Strom |

## Gut zu wissen

- Das Blatt zeigt das offene Haus von vorn. Jede Linie ist ein Brett; die Tiefe
  steht unter *Abmessungen und Material*.
- Zimmer nebeneinander teilen sich beim Bauen ihre Wand. Außenwände gehen durch,
  Böden liegen dazwischen, Zwischenwände stehen auf den Böden.
- Enden an Dachschrägen sind genähert: vor dem Kleben anpassen.
- Das Heft wird bei jedem Öffnen neu berechnet. Der Leitungsplan auf dem Blatt
  nicht: nach Änderungen neu verdrahten.
- *Haus* und *Beispielhaus* lassen sich rückgängig machen, aber nicht
  wiederholen.
- Zum Drucken in A4 im Druckdialog unter *Optionen* das Papier wählen.
- Katalog: 72 Stücke in 7 Gruppen. Puppenmaßstab 1:6 bis 1:24.

## Technik

- Der Kopf von `puppen.goc` erklärt Aufbau, Dateien und Ablauf.
- Neues Möbel: Anleitung im Kopf von `gsym.goh`, Bauweisen in `gmoebel.goh`.
- `tools/make_icon.py` erzeugt die Symbole, `tools/pruefe_tasten.py` prüft die
  unterstrichenen Buchstaben der Menüs.
- Schrift: Bedienung und Heftfenster nehmen die Systemschrift von GEOS
  (Berkeley), der Druck und die Texte auf dem Blatt URW Sans. Berkeley gibt es
  nur in festen Größen; sie lässt sich nicht drehen und nicht zoomen.
- Fenster und Papier brechen gleich um: gemessen wird die breitere der beiden
  Schriften (`MeasureBookFonts` in `gheft.goh`).
- Kennung PUPP, Dokumente PUPD, Hersteller-ID 16506.
- Ausgangspunkt ist der Küchenplaner 1.0.

## Bauen

Mit dem FreeGEOS-SDK (bluewaysw/pcgeos) und Open Watcom 2:

```
cp -r Puppenstube $LOCAL_ROOT/Appl/Puppenstube
cd $LOCAL_ROOT/Appl/Puppenstube
mkmf && pmake depend
pmake puppen.geo puppenec.geo
```

---

## Version 1.0.4 (29. Dezember 2026)

Gute Variablen und hilfreiche, verständliche Kommentare gemäß den
Handbüchern: restliche kryptische lokale Namen sprechend umbenannt
(rund 1.900 Stellen), fehlende Funktions-Kopfkommentare und
Schritt-Kommentare ergänzt (rund 1.560 Kommentarzeilen netto),
Formeln und Erfahrungswerte erklärt bzw. ehrlich als Herkunft nicht
dokumentiert markiert. Verhalten, sichtbare Texte außer der
Versionsnummer, Ressourcen und gespeicherte Daten unverändert;
mechanisch bewiesen (Code ohne Kommentare identisch bis auf
Umbenennungen, String-Literale bytegleich). Von Johannes bestätigt
(„alles geht“) und hochgeladen.

## Version 1.0.3 (29. Dezember 2026)

Bastelheft im Fenster mit Systemschrift Berkeley statt URW Sans; Umbruch wie
im Druck, Seite in Druckgröße ohne den äußersten Rand. Dazu die erklärenden
Kommentare der Planer-Engine aus dem GitHub-Stand und die KI-Zeile im
Info-Fenster aus 1.0.2. Von Johannes bestätigt („geht alles“); durch 1.0.4 ersetzt.

## Version 1.0.2 (28. Dezember 2026)

Info-Fenster ergänzt: „Programmiert mit Hilfe von KI (Muse, ChatGPT und Claude)“. Übrige Info-Inhalte, Logo und ESC/OK unverändert; nur die Patch-Version ist erhöht.

2026 © Johannes Möller, Syhra · Apache-2.0

## Echte GeoWrite-Hilfe (25. Dezember 2026)

Aus `hilfe/puppenstube.txt` wurde die compilierte Hilfedatei `fertig/PUPPENH.000` („Puppenstube Hilfe“) erzeugt (mit `tools/hilfe.py`; Inhaltsverzeichnis mit blauen Pfeilen). Sie gehört nach `USERDATA\HELP`; F1 bzw. das Fragezeichen öffnet sie. Nur eine Sprachfassung mit demselben Langnamen darf dort liegen.

## Sprechende Namen 1.0.1 (27. Dezember 2026)

Das Küchenplaner-Engine-Glossar und die Puppenstube-eigenen
Kurzcluster sind umbenannt (rund 8.200 Stellen, siehe
`ARCHITEKTUR.md`), Verhalten und sichtbare Texte außer der
Versionsnummer unverändert, Hilfe/F1-Stand erhalten.
NC/EC bauen mit 0 Compiler-Warnungen.
