# ==============================================================================
# Ansys HFSS (AEDT IronPython) Script:
# 2.4 GHz Parabolic Reflector Antenna (D = 600 mm, f/D = 0.4, f = 240 mm)
#
# Run inside Ansys Electronics Desktop:
#   Tools -> Run Script -> select this file
#
# Note: Generated from project specifications; not yet executed in AEDT
# because Ansys HFSS is not installed on the generating machine.
# ==============================================================================

import ScriptEnv

ScriptEnv.Initialize("Ansoft.ElectronicsDesktop")
oDesktop.RestoreWindow()

oProject = oDesktop.GetActiveProject()
if not oProject:
    oProject = oDesktop.NewProject()

oDesign = oProject.InsertDesign("HFSS", "ParabolicDish_2450MHz", "DrivenModal", "")
oEditor = oDesign.SetActiveEditor("3D Modeler")

# ------------------------------------------------------------------------------
# 1. Design Variables (matching project specifications)
# ------------------------------------------------------------------------------
variables = [
    ("D_dish", "600mm"),      # Dish aperture diameter (depth = D^2 / (16*f) = 93.75 mm)
    ("f_over_D", "0.4"),      # Focal length to diameter ratio
    ("f_focal", "f_over_D * D_dish"),  # 240 mm focal point along +Z
    ("R_dish", "D_dish / 2"),          # 300 mm radius
    ("L_dipole", "56mm"),     # Tuned ~lambda/2 dipole feed at 2.45 GHz
    ("R_wire", "1mm"),        # Feed conductor radius
    ("Gap_feed", "2mm"),      # Lumped port gap width
    ("air_pad", "40mm"),      # > lambda/4 (30.6 mm) radiation boundary clearance
]

for name, val in variables:
    oDesign.ChangeProperty([
        "NAME:AllTabs",
        [
            "NAME:LocalVariableTab",
            ["NAME:PropServers", "LocalVariables"],
            ["NAME:NewProps", [
                "NAME:" + name,
                "PropType:=", "VariableProp",
                "UserDef:=", True,
                "Value:=", val,
            ]],
        ],
    ])

# ------------------------------------------------------------------------------
# 2. Parabolic Reflector Dish Surface: z = (x^2 + y^2) / (4 * f_focal)
# ------------------------------------------------------------------------------
oEditor.CreateEquationSurface(
    [
        "NAME:EquationBasedSurfaceParameters",
        "XuvFunction:=", "_u * cos(_v)",
        "YuvFunction:=", "_u * sin(_v)",
        "ZuvFunction:=", "(_u * _u) / (4 * f_focal)",
        "uStart:=", "0mm",
        "uEnd:=", "R_dish",
        "vStart:=", "0",
        "vEnd:=", "2 * pi",
        "Version:=", 1,
    ],
    [
        "NAME:Attributes",
        "Name:=", "ParabolicReflector",
        "Flags:=", "",
        "Color:=", "(160 175 190)",
        "Transparency:=", 0.25,
        "PartCoordinateSystem:=", "Global",
        "UDMId:=", "",
        "MaterialValue:=", '"vacuum"',
        "SurfaceMaterialValue:=", '""',
        "SolveInside:=", True,
        "ShellElement:=", False,
        "ShellElementThickness:=", "0mm",
        "IsMaterialEditable:=", True,
        "UseMaterialAppearance:=", False,
        "IsLightweight:=", False,
    ],
)

# ------------------------------------------------------------------------------
# 3. 50-Ohm Half-Wave Dipole Feed at Focus (0, 0, f_focal), oriented along X
# ------------------------------------------------------------------------------
oEditor.CreateCylinder(
    [
        "NAME:CylinderParameters",
        "XCenter:=", "-L_dipole / 2",
        "YCenter:=", "0mm",
        "ZCenter:=", "f_focal",
        "Radius:=", "R_wire",
        "Height:=", "(L_dipole - Gap_feed) / 2",
        "WhichAxis:=", "X",
        "NumSides:=", "0",
    ],
    [
        "NAME:Attributes",
        "Name:=", "Dipole_Arm_Neg",
        "Flags:=", "",
        "Color:=", "(204 119 34)",
        "Transparency:=", 0,
        "PartCoordinateSystem:=", "Global",
        "UDMId:=", "",
        "MaterialValue:=", '"copper"',
        "SurfaceMaterialValue:=", '""',
        "SolveInside:=", False,
        "IsMaterialEditable:=", True,
        "UseMaterialAppearance:=", False,
        "IsLightweight:=", False,
    ],
)

oEditor.CreateCylinder(
    [
        "NAME:CylinderParameters",
        "XCenter:=", "Gap_feed / 2",
        "YCenter:=", "0mm",
        "ZCenter:=", "f_focal",
        "Radius:=", "R_wire",
        "Height:=", "(L_dipole - Gap_feed) / 2",
        "WhichAxis:=", "X",
        "NumSides:=", "0",
    ],
    [
        "NAME:Attributes",
        "Name:=", "Dipole_Arm_Pos",
        "Flags:=", "",
        "Color:=", "(204 119 34)",
        "Transparency:=", 0,
        "PartCoordinateSystem:=", "Global",
        "UDMId:=", "",
        "MaterialValue:=", '"copper"',
        "SurfaceMaterialValue:=", '""',
        "SolveInside:=", False,
        "IsMaterialEditable:=", True,
        "UseMaterialAppearance:=", False,
        "IsLightweight:=", False,
    ],
)

# Lumped Port Sheet spanning the central feed gap
oEditor.CreateRectangle(
    [
        "NAME:RectangleParameters",
        "IsCovered:=", True,
        "XStart:=", "-Gap_feed / 2",
        "YStart:=", "-R_wire",
        "ZStart:=", "f_focal",
        "Width:=", "Gap_feed",
        "Height:=", "2 * R_wire",
        "WhichAxis:=", "Z",
    ],
    [
        "NAME:Attributes",
        "Name:=", "LumpedPort_Sheet",
        "Flags:=", "",
        "Color:=", "(255 0 0)",
        "Transparency:=", 0,
        "PartCoordinateSystem:=", "Global",
        "UDMId:=", "",
        "MaterialValue:=", '"vacuum"',
        "SurfaceMaterialValue:=", '""',
        "SolveInside:=", True,
        "IsMaterialEditable:=", True,
        "UseMaterialAppearance:=", False,
        "IsLightweight:=", False,
    ],
)

# ------------------------------------------------------------------------------
# 4. Radiation Air Box
# ------------------------------------------------------------------------------
oEditor.CreateBox(
    [
        "NAME:BoxParameters",
        "XPosition:=", "-(R_dish + air_pad)",
        "YPosition:=", "-(R_dish + air_pad)",
        "ZPosition:=", "-air_pad",
        "XSize:=", "2 * (R_dish + air_pad)",
        "YSize:=", "2 * (R_dish + air_pad)",
        "ZSize:=", "f_focal + 2 * air_pad",
    ],
    [
        "NAME:Attributes",
        "Name:=", "RadAirBox",
        "Flags:=", "",
        "Color:=", "(143 175 143)",
        "Transparency:=", 0.92,
        "PartCoordinateSystem:=", "Global",
        "UDMId:=", "",
        "MaterialValue:=", '"vacuum"',
        "SurfaceMaterialValue:=", '""',
        "SolveInside:=", True,
        "IsMaterialEditable:=", True,
        "UseMaterialAppearance:=", False,
        "IsLightweight:=", False,
    ],
)

# ------------------------------------------------------------------------------
# 5. Boundaries & Excitation (Perfect E Dish, 50-Ohm Lumped Port, Radiation Box)
# ------------------------------------------------------------------------------
oModule_boundary = oDesign.GetModule("BoundarySetup")

oModule_boundary.AssignPerfectE([
    "NAME:PerfE_Dish",
    "InfGroundPlane:=", False,
    "Objects:=", ["ParabolicReflector"],
])

port_face_ids = [int(fid) for fid in oEditor.GetFaceIDs("LumpedPort_Sheet")]
oModule_boundary.AssignLumpedPort([
    "NAME:LumpedPort1",
    "Faces:=", port_face_ids,
    "DoDeembed:=", False,
    "RenormalizeAllTerminals:=", True,
    [
        "NAME:Modes",
        [
            "NAME:Mode1",
            "ModeNum:=", 1,
            "UseIntLine:=", True,
            [
                "NAME:IntLine",
                "Coordinate System:=", "Global",
                "Start:=", ["-Gap_feed / 2", "0mm", "f_focal"],
                "End:=", ["Gap_feed / 2", "0mm", "f_focal"],
            ],
            "AlignmentGroup:=", 0,
            "CharImp:=", "Zpi",
            "RenormImp:=", "50ohm",
        ],
    ],
    "ShowReporterFilter:=", False,
    "ReporterFilter:=", [True],
    "Impedance:=", "50ohm",
])

oModule_boundary.AssignRadiation([
    "NAME:Rad1",
    "Objects:=", ["RadAirBox"],
    "IsAged:=", False,
])

# ------------------------------------------------------------------------------
# 6. Analysis Setup (2.45 GHz) & Wi-Fi Band Sweep (2.3 - 2.6 GHz)
# ------------------------------------------------------------------------------
oModule_analysis = oDesign.GetModule("AnalysisSetup")

oModule_analysis.InsertSetup(
    "HfssDriven",
    [
        "NAME:Setup1",
        "Frequency:=", "2.45GHz",
        "MaxDeltaS:=", 0.02,
        "Maximum Passes:=", 12,
        "Minimum Passes:=", 2,
        "Minimum Converged Passes:=", 1,
        "Percent Refinement:=", 30,
        "IsEnabled:=", True,
        "Basis Order:=", 1,
        "UseMatrixConv:=", False,
        "SetLambdaTarget:=", True,
        "Target:=", 0.3333,
        "UseSolverDomains:=", False,
        "SaveFields:=", True,
        "SupersortSolver:=", False,
        "SmoothBlends:=", True,
        "MuepsMin:=", 0,
        "InitMeshFromPrev:=", False,
    ],
)

oModule_analysis.InsertFrequencySweep(
    "Setup1",
    [
        "NAME:Sweep1",
        "Enabled:=", True,
        "RangeType:=", "LinearCount",
        "StartFreq:=", "2.3GHz",
        "StopFreq:=", "2.6GHz",
        "Count:=", 151,
        "SweepType:=", "Interpolating",
        "SaveFields:=", False,
        "SaveRadFields:=", False,
        "ExtrapolateToDC:=", False,
    ],
)

# ------------------------------------------------------------------------------
# 7. Far-Field Infinite Sphere Setup
# ------------------------------------------------------------------------------
oModule_rad = oDesign.GetModule("RadField")
oModule_rad.InsertFarFieldSphereSetup([
    "NAME:Infinite Sphere1",
    "UseCustomRadiationSurface:=", False,
    "ThetaStart:=", "0deg",
    "ThetaStop:=", "180deg",
    "ThetaStep:=", "2deg",
    "PhiStart:=", "-180deg",
    "PhiStop:=", "180deg",
    "PhiStep:=", "2deg",
    "UseLocalCS:=", False,
])

oEditor.FitAll()
print("2.45 GHz Parabolic Reflector model created. Ready for Validate & Analyze All.")
