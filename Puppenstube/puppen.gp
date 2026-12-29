##############################################################################
#
#  PROJEKT:   Puppenstube 1.0.4 fuer FreeGEOS
#  DATEI:     puppen.gp  -  Geode-Parameter fuer den GLUE-Linker
#
##############################################################################

name     puppen.app
longname "Puppenstube"

# Kennung PUPP mit eigener Hersteller-ID 16506 (Programm und Icon)
tokenchars "PUPP"
tokenid    16506

type   appl, process, single
class  GProcessClass
appobj GApp

heapspace 9000
stack     8000

# Neue Bibliotheken nur unten anhaengen: In gespeicherten Dokumenten
# stehen Verweise auf Klassen ueber die Nummer der Bibliothek.
library geos
library ui
library ansic
library grobj
library spool
library ruler
library bitmap
library spline
library text
library spell
library color
library impex

resource AppResource    ui-object
resource Interface      ui-object
resource FileMenuUI     ui-object
resource EditMenuUI     ui-object
resource OptionsMenuUI  ui-object
resource GeometryMenuUI ui-object
resource AttributeMenuUI ui-object
resource TextMenuUI     ui-object
resource ToolBarsUI     ui-object
resource PlanUI         ui-object
resource WallToolUI     ui-object read-only shared
resource RoomToolUI     ui-object read-only shared
resource AreaToolUI     ui-object read-only shared
resource DoorToolUI     ui-object read-only shared
resource WindowToolUI   ui-object read-only shared
resource SymbolToolUI   ui-object read-only shared
resource LampToolUI     ui-object read-only shared
resource DimToolUI      ui-object read-only shared
resource ActionToolUI   ui-object read-only shared
resource PlanDlgUI      ui-object
resource PrevUI         object
resource ICONRESOURCE   lmem read-only shared
resource StringsUI      lmem read-only shared
resource SymTextUI      lmem read-only shared
resource BookTextUI     lmem read-only shared
resource StepTextUI     lmem read-only shared
resource DocGroupUI     object
resource DocTempUI      object read-only shared
resource DispTempUI     ui-object read-only shared
resource BodyTempUI     object read-only shared

resource DocCode        code read-only shared
resource MathCode       code read-only shared
resource ObjCode        code read-only shared
resource SymCode        code read-only shared
resource PieceCode      code read-only shared
resource AreaCode       code read-only shared
resource ToolCode       code read-only shared
resource BuildCode      code read-only shared
resource HouseCode      code read-only shared
resource WireCode       code read-only shared
resource CmdCode        code read-only shared
resource MakeCode       code read-only shared
resource PlateCode      code read-only shared
resource DreiCode       code read-only shared
resource TextCode       code read-only shared
resource BookCode       code read-only shared
resource CtrlCode       code read-only shared

# Klassen, die in der Dokumentdatei stehen (Reihenfolge nicht aendern)
export GBodyClass

# uebrige Klassen
export GDocumentClass
export GDisplayClass
export GHeadClass
export GPrevClass
export GDreiClass
export GBookClass
export GPlanControlClass
