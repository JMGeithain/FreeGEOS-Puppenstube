# Architektur – Puppenstube für FreeGEOS

Ein Modul `Puppenstube/puppen.goc` (Typen, Klassen, globaler
Zustand, Programm- und Dokumentobjekte, Oberfläche) mit den
eingebundenen `.goh`-Dateien je Aufgabe: `gdraw`/`gplan`
(Oberfläche GeoDraw bzw. Menü und Leiste „Puppenstube“), `gctrl`
(Werkzeuggruppen), `gdoc` (Dokument, Lineale, Drucken), `gmath`
(Millimeter ↔ Punkte, Zahlen als Text), `gobj` (Zeichenobjekte
erzeugen und wiederfinden), `gsym` (Katalog der Möbel und
Bewohner, Vorderansicht), `gteil` (Blatt lesen: Bretter,
Öffnungen, Möbel; Zuschnitt), `garea` (Zimmer beschriften,
Maßstab), `gtool` (Werkzeuge: Maus, Fangen, Vorschau), `gbau`
(Haus nach Maß und Beispielhaus), `gstrom` (Elektrik),
`gcmd` (Befehle aus Menü, Leiste und Dialogen), `gmoebel`
(Bauteile der Möbel), `gplatte` (Bretter auf Platten verteilen),
`gtext` (Texte des Bastelhefts), `gdrei` (3D-Ansicht), `gheft`
(Bastelheft: Umbruch, Bilder, Fenster, Drucken),
`gicon`/`glogo` (Symbole und Logo).

Das Zeichenblatt ist ein GrObjBody der GrObj-Bibliothek; alle
Bretter, Öffnungen und Möbel sind gewöhnliche Zeichenobjekte.
Eine Marke im Linienattribut (`MARK_…`, Gehrungsgrenze) sagt,
was ein Objekt ist; `AnalysePlan()` liest das Blatt jedes Mal
frisch und macht daraus Bretter mit genauem Zuschnitt,
Öffnungen und Möbel. Daraus entstehen Bastelheft, 3D-Bild und
Prüfung – eine zweite Buchführung gibt es nicht. Gerechnet wird
in ganzen Millimetern am Modell, auf dem Blatt in Punkten mit
16 Bit Nachkomma. Der Kopf von `puppen.goc` erklärt den Ablauf
am Beispiel „Möbel einsetzen“.

## Glossar sprechende Namen 1.0.1

Regel wie beim Küchenplaner-Muster 1.0.1 (Johannes,
27.12.2026: Planer-Engine-Glossar auf die Geschwister
übertragen, Verhalten unverändert):

1. **Typen sagen, was sie sind, Felder sagen, was sie
   enthalten** (`Piece{catalogId, centerXMm, centerYMm,
   widthMm, heightMm}`, `Wall{start, end, direction, length,
   thickness}`, `Board{…, thickness, directionKind,
   boardClass, startAllowanceMm, endAllowanceMm, partIndex}`).
2. **Lokale Namen sagen ihre Rolle in dieser Funktion**
   (`piece`, `wall`, `board`, `opening`, `object`,
   `memoryHandle`, `textEnd`). Kurzes `i`/`j`/`x`/`y` in engen
   Schleifen und Koordinaten (`FixedPoint.x/y`,
   `PlanElement.x1…y2`, `Board.x0…y1`) darf bleiben.
3. **Nicht anfassen:** Ressourcen-/Token-Namen (`PUPP`, `PUPD`,
   Hersteller-ID 16506), UI-Objektnamen (`GP…`, `GD…`, `GT…`,
   `Str…`), sichtbare Texte außer der Versionsnummer,
   gespeicherte Dokumentdaten (Markenwerte, Katalognummern,
   Instanzvariablen `GBI_…`). String-Literale bleiben bytegleich
   (geprüft, einzige Änderung „Version 1.0.1“).
4. **Kommentare mit umbenennen**, wo sie alte Namen nennen.
5. **Beweis:** Menübuchstaben-Test grün, NC/EC 0
   Compiler-Warnungen, Basebox Musterhaus/Kernfunktionen/
   Info/ESC/F1, Johannes-Retest vor Upload.

### Planer-Engine – vom Küchenplaner übernommen

| Bereich | alt → neu |
|---|---|
| Typen | `FPt` → `FixedPoint`, `Trans{e11,e12,e21,e22,c,w,h}` → `PlanTransform{matrix11,matrix12,matrix21,matrix22,center,width,height}`, `GhostLine` bleibt |
| Wand/Teil | `Wall{a,b,u,len,th}` → `Wall{start,end,direction,length,thickness}`, `Piece{id,x,y,w,h}` → `Piece{catalogId,centerXMm,centerYMm,widthMm,heightMm}` |
| Zustand | `gBody/gScale` → `activeBody/activeScale`, `curTool/toolBusy` → `currentTool/toolSwitching`, `opts` → `planOptions`, `undoLast` → `undoLastObject`, `nWalls/nPieces` → `wallCount/pieceCount`, `lastEnd/haveLast` → `lastWallEnd/haveLastWallEnd` |
| Vorgaben | `wallMm` → `wallThicknessMm`, `roomName` → `roomNameIndex`, `snapMm/gridMm` → `snapGridMm/visibleGridMm` |
| Zug/Vorschau | `p0/p1` → `dragStart/dragEnd`, `dragging` → `mouseDragging`, `ghost/nGhost/ghostOn` → `ghostLines/ghostLineCount/ghostVisible`, `hitWall/hitPos` → `openingWallIndex/openingPosition`, `symPos` → `symbolPosition` |
| Konstanten | `T_…` → `TOOL_…` (`T_DIM` → `TOOL_DIMENSION`), `OP_…` → `OPTION_…`, `DK_…` → `DOOR_…`, `C_…` → `COLOR_…` (`C_WHT/C_BLK/C_YELL` → `COLOR_WHITE/COLOR_BLACK/COLOR_YELLOW`), `CE_…` → `CELL_…`, `RA_…` → `ROOM_AREA_…`, `MAXWALL/MAXPIECE/MAXGHOST/MAXCUT` → `WALL_MAX/PIECE_MAX/GHOST_LINE_MAX/CUT_LINE_MAX`, `DEF_…` → `DEFAULT_…`, `NCAT` → `CATEGORY_COUNT` |
| Rechnen/Text | `AbsW` → `AbsoluteFixed`, `Hypot` → `VectorLength`, `Dot` → `DotProduct`, `Along` → `PointAlong`, `PutS/PutN/PutCm/PutField` → `AppendText/AppendNumber/AppendCentimeters/AppendListField`, `WW(…)` → `FixedAsDWord(…)`, `RND` → `RoundToPoint` |
| Objekte/Teile | `GetTrans/MapVec/Compose` → `ReadTransform/MapVector/ComposeTransform`, `CollectObj` → `CollectObject`, `MulDir/AbsL` → `MultiplyByDirection/AbsoluteMm`, `rgb` → `colorRgbTable`, `lineStyle` → `currentLineStyle` |
| Dokument/Steuerung | `GetMap/SetMap` → `ReadMapBlock/WriteMapBlock`, `DocObj` → `DocumentObject`, `SetBounds` → `ApplySheetBounds`, `FillPart` → `FillControlPart`, `SetList` → `SetListSelection` |
| Werkzeuge/Befehle | `Status/StatusHint/Tell` → `SetStatusText/ShowToolHint/ShowMessage`, `Direction` → `DirectionAndLength`, `DimParts` → `AddDimensionParts`, `WallBox` → `AddWallBox`, `ShowMove` → `ShowDragPreview`, `Finish` → `FinishDrag`, `IsOrtho/InWall` → `IsOrthogonal/PointInWall`, `ShowSymbol` → `RefreshSymbolPreview`, `StoreBody/LoadBody` → `StoreBodySettings/LoadBodySettings`, `CatStart` → `CategoryStart` |
| Lokale Rollen | `o` → `object`/`opening`, `p` → `piece`/`point`/`textEnd`/`placedPart`, `w` → `wall`, `b` → `board`, `c` → `center`, `u/v` → `direction`/`perpendicular`, `mh/bi/psr/gi/vb` → `memoryHandle/bodyInstance/pageSizeReport/initializeData/vmBlockHandle`, `buf/txt` → `textBuffer/labelText`, `ans/dir/ang/len/pos/dist` → `answer/directionIndex/angle/length/positionAlong/signedDistance` |

### Puppenstube-eigene Teile

| Bereich | alt → neu |
|---|---|
| Auswahl/Maße | `symCat/symId/symW/symH` → `chosenCategory/chosenSymbolId/chosenWidthMm/chosenHeightMm`, `doorKind/doorCm/winSize/lampId` → `chosenDoorKind/chosenDoorWidthCm/chosenWindowSizeIndex/chosenLampId`, `dollScale/depthMm/backMm/matNo/plateW/plateH/wallpCol/floorCol` → `dollScaleDenominator/houseDepthMm/backWallThicknessMm/materialIndex/plateWidthMm/plateHeightMm/wallpaperColorIndex/floorColorIndex`, `ang3/tilt3/furn3` → `viewAngle3d/viewTilt3d/showFurniture3d` |
| Katalog | `syms/SymDef/SymEl` → `catalogPieces/CatalogPiece/PlanElement`, Felder `cat/place/w/h/d/make/p/q/flags/col/el` → `category/placeKind/width/height/depth/makeKind/makeValueP/makeValueQ/symbolFlags/sideColor/elements`, `t/f` → `kind/fill`, `eSofa/…` → `elementsSofa/…`, `NSYM` → `CATALOG_COUNT`, `SYM_…` → `CATALOG_…`, Makros `R/O/E/L/S/BOX/END` → `RectElement/RoundElement/EllipseElement/LineElement/AcrossElement/BoxElement/EndElement` |
| Konstanten eigen | `BD_…` → `BOARD_…`, `BC_…` → `BOARD_CLASS_…`, `E_…` → `ELEMENT_…`, `P_…` → `PLACE_…`, `MK_…` → `MAKE_…`, `SF_…` → `SYMBOL_FLAG_…`, `U_…` → `UNIT_…`, `HF_…` → `HOUSE_PICTURE_…`, `PF_…` → `FEATURE_…`, `PG_…` → `PAGE_…`, `PIC_…` → `PICTURE_…`, `CH_…` → `CHAPTER_…`, `NCOLOR/NWALLP/NFLOORC/NCLASS/NUNIT/NCHAPTER` → `…_COUNT` |
| Analyse | `boards/parts/opens` bleiben, `nBoards/nParts/nOpens` → `boardCount/partCount/openingCount`, `hX0/hY0/hX1/hY1/hEave/hRoof` → `houseMinXMm/houseMinYMm/houseMaxXMm/houseMaxYMm/houseEaveYMm/houseHasSlantedRoof`, `needAnalyse` → `analysisNeeded`, `Analyse/DelBoard/BoardLen` → `AnalysePlan/DeleteBoard/BoardLengthMm`, `Part{cls,len,th,n,board,opens}` → `Part{boardClass,length,thickness,count,boardIndex,openingCount}`, `Opening{x,y,len,across,kind,board}` → `Opening{centerXMm,centerYMm,length,depthWidthMm,openingKind,boardIndex}` |
| Haus/Beispiel | `House/hs` → `HousePlan/housePlan`, Felder `width/clear/floors/rooms/roof/rise/org` → `widthMm/clearHeightMm/floorCount/roomsPerFloor/roofKind/roofRiseMm/origin`, `Item{id,floor,x,up}` → `SampleItem{catalogId,floorIndex,positionXMm,heightOffsetMm}`, `HousePt/FloorY/Furnish` → `HousePoint/FloorYMm/FurnishSampleHouse` |
| Möbelbau/Platten | `mk/nMk/Mk` → `makeParts/makePartCount/AddMakePart`, `MakePart{name,unit,n,a,b}` → `MakePart{nameIndex,unitKind,count,widthMm,heightMm}`, `FurnTh/StripTh` → `FurnitureThicknessMm/StripThicknessMm`, `placed/nPlaced/plateTh/plateUsed/nPlates/nTooBig/nBack/backW` → `placedParts/placedCount/plateThicknessMm/plateUsedHeightMm/plateCount/tooBigCount/backStripCount/backStripWidthMm`, `Placed{part,plate,x,y,w,h,th}` → `PlacedPart{partIndex,plateIndex,leftMm,topMm,widthMm,heightMm,thickness}`, `Strip{plate,y,h,x}` → `PlateStrip{plateIndex,topMm,heightMm,usedWidthMm}` |
| Elektrik | `sources/Source{volt10,ohm,ma,maxMa}` → `powerSources/PowerSource{voltageTenths,resistorOhm,milliamp,maxMilliamp}`, `elLamps/elLeds/elSource/elSrcPiece/elSwitches/elSplits/elMa/elCable` → `electricLampCount/electricLedCount/electricSourceIndex/electricSourcePieceIndex/electricSwitchCount/electricSplitterCount/electricTotalMilliamp/electricCableMm`, `CableLen/WireAll` → `CableLengthMm/WireAllLamps` |
| Bastelheft | `bk/bkEnd/bkFull` → `bookTextEnd/bookTextLimit/bookTextFull`, `hBook/nPages/pageOfs/chapPage/pgs/flowX/flowB/hpNum/hpDen` → `bookTextHandle/bookPageCount/pageOffsets/chapterPages/pageGState/flowLeftX/flowBottomY/housePictureScaleNum/housePictureScaleDen`, `kinds/Kind{id,w,h,n}` → `furnitureKinds/FurnitureKind{catalogId,widthMm,heightMm,count}`, `Beg/Add/AddS/AddN/AddCm/Nl/Ln/Say/SayPiece` → `BeginBookLine/AppendBookField/AppendBookText/AppendBookNumber/AppendBookCentimeters/AppendBookNewline/AppendBookLine/AddCheckLine/AddPieceCheckLine`, `HX/HY` → `HousePictureX/HousePictureY` |
| 3D | `solid/nSolid/before` → `solids3d/solidCount/mustDrawBefore`, `Solid{x,z,y0,y1,id,col,top}` → `Solid3d{cornerXMm,cornerZMm,backYMm,frontYMm,catalogId,sideColor,topColor}`, `eyeX/…/midX/…/eyeR` → `eyeXMm/…/targetXMm/…/eyeDistanceMm`, `cA/sA/cT/sT` → `cameraAngleCos/cameraAngleSin/cameraTiltCos/cameraTiltSin`, `prMinX/…/prNum/prDen/prCx/prCy` → `projectedMinX/…/projectionScaleNum/projectionScaleDen/projectionCenterX/projectionCenterY`, `dgs` → `drawingGState`, `Project/Point3/Fill3/Face3/Draw3D/BoxSolid/SideVotes` → `ProjectPoint/ProjectToScreen/FillPolygon3d/DrawSolidFace/DrawView3d/MakeBoxSolid/CountSideVotes` |
| Steuerung | `wallKids/…/wallFeat/…` → `wallChildren/…/wallFeatures/…`, `kids/feat` → `childInfos/featureInfos` |

Umfang 1.0.1: rund 8.200 umbenannte Stellen (Engine-Globale
und -Felder, Puppenstube-Globale und -Felder sowie lokale Namen
in den Funktionen/Methoden), keine Verhaltensänderung.

## Namen und Kommentare 1.0.4 (29. Dezember 2026)

Restlücken der 1.0.1-Runde geschlossen: kryptische lokale und
Parameter-Namen (ein Buchstabe außer `i`/`j`/`x`/`y` in engen
Schleifen, Kurzcluster wie `n/t/v/w/h/k/d/r/q/o/c/s/a/b`) sagen
jetzt ihre Rolle in der Funktion, z. B. `lockedMapBlock`,
`sheetBounds`, `catalogId`, `worldXMm`, `fontSizePt`,
`symbolFlags`, `cutLines`. Mehrfach benutzte Variablen wurden
rollenrein aufgetrennt. Fehlende Funktions-/Methoden-
Kopfkommentare (Zweck, Eingaben, Zustandsänderung,
Rückgabe/Nachrichtenwirkung) und Schritt-Kommentare in langen
Strecken ergänzt, UI-Ressourcen in `gdraw.goh`/`gplan.goh` mit
Abschnitts-Kommentaren erklärt (Hotkeys, Nachrichtenziele,
Dialoge, Feldgrenzen). Formeln und Magic Numbers aus dem Code
erklärt; Werte ohne belegte Herkunft ehrlich als
Erfahrungswerte markiert. Implizite Nachrichten-Parameter aus
Klassen-/Oberklassen-Definitionen und Strukturfelder
(`x/y`, `x0/y0/x1/y1`) bleiben, Ressourcen-/Token-/UI-Namen,
sichtbare Texte außer der Version und gespeicherte Daten
unverändert. Beweis: Token-Vergleich ohne Kommentare identisch
bis auf Umbenennungen, String-Literale bytegleich, NC/EC-Bau
und ISUI-Test, Johannes-Retest vor Upload.
