from docx import Document
from docx.shared import Inches, Pt
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT, WD_CELL_VERTICAL_ALIGNMENT

doc = Document()
sec = doc.sections[0]
sec.top_margin = Inches(0.6)
sec.bottom_margin = Inches(0.6)
sec.left_margin = Inches(0.7)
sec.right_margin = Inches(0.7)

title = doc.add_heading("Lotka–Volterra Equations vs SIR Model", 0)
title.alignment = WD_ALIGN_PARAGRAPH.CENTER

p = doc.add_paragraph(
    "A concise comparison of the two mathematical models, their equations, variables, "
    "interpretation, assumptions, and typical applications."
)

doc.add_heading("1. Equations at a Glance", level=1)

table = doc.add_table(rows=1, cols=3)
table.alignment = WD_TABLE_ALIGNMENT.CENTER
table.style = "Table Grid"
hdr = table.rows[0].cells
hdr[0].text = "Aspect"
hdr[1].text = "Lotka–Volterra"
hdr[2].text = "SIR"

rows = [
    ("Purpose", "Models interaction between predator and prey populations.",
     "Models the spread of an infectious disease through a population."),
    ("Main variables", "x = prey population; y = predator population",
     "S = susceptible; I = infected; R = recovered/removed"),
    ("Equations",
     "dx/dt = αx − βxy\n\ndy/dt = δxy − γy",
     "dS/dt = −βSI/N\n\ndI/dt = βSI/N − γI\n\ndR/dt = γI"),
    ("Key rates", "α = prey growth rate\nβ = predation rate\nδ = predator reproduction rate from prey\nγ = predator death rate",
     "β = transmission/infection rate\nγ = recovery rate"),
    ("Flow", "Prey grow → predators consume prey → predators reproduce → predators die",
     "Susceptible → Infected → Recovered"),
    ("Typical behavior", "Can produce oscillations between prey and predator populations.",
     "Can produce an epidemic wave where infections rise and then fall."),
]
for a, b, c in rows:
    cells = table.add_row().cells
    cells[0].text = a
    cells[1].text = b
    cells[2].text = c
    for cell in cells:
        cell.vertical_alignment = WD_CELL_VERTICAL_ALIGNMENT.CENTER

doc.add_heading("2. Understanding the Lotka–Volterra Equations", level=1)
doc.add_paragraph(
    "The basic Lotka–Volterra predator–prey model describes how two interacting populations "
    "change over time."
)

for text in [
    "dx/dt = αx − βxy",
    "dy/dt = δxy − γy",
]:
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r = p.add_run(text)
    r.bold = True
    r.font.size = Pt(12)

doc.add_paragraph(
    "For the prey equation, αx represents natural prey growth, while βxy represents prey "
    "lost because of encounters with predators. For the predator equation, δxy represents "
    "predator growth supported by consuming prey, while γy represents natural predator death."
)

doc.add_heading("3. Understanding the SIR Equations", level=1)
doc.add_paragraph(
    "The basic SIR model divides the population into three compartments and models movement "
    "between them."
)

for text in [
    "dS/dt = −βSI/N",
    "dI/dt = βSI/N − γI",
    "dR/dt = γI",
]:
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r = p.add_run(text)
    r.bold = True
    r.font.size = Pt(12)

doc.add_paragraph(
    "The infected population changes according to a particularly useful relationship: "
    "new infections minus recoveries. New infections are βSI/N, while recoveries are γI."
)

doc.add_heading("4. Direct Comparison", level=1)

table2 = doc.add_table(rows=1, cols=3)
table2.style = "Table Grid"
table2.alignment = WD_TABLE_ALIGNMENT.CENTER
h = table2.rows[0].cells
h[0].text = "Feature"
h[1].text = "Lotka–Volterra"
h[2].text = "SIR"

comparisons = [
    ("Type", "Population interaction model", "Compartmental epidemic model"),
    ("System being modeled", "Predator–prey ecosystem", "Disease transmission"),
    ("Number of basic populations/groups", "2", "3"),
    ("Interaction", "Predators consume prey", "Susceptible people become infected through transmission"),
    ("Growth/loss mechanism", "Prey birth, predation, predator reproduction, predator death",
     "Infection and recovery"),
    ("Typical state change", "Prey ↔ predator interaction", "S → I → R"),
    ("Main objective", "Understand population dynamics and predator–prey cycles",
     "Understand and predict disease spread"),
    ("Deterministic form", "Yes, the basic equations are deterministic",
     "Yes, the basic differential-equation SIR model is deterministic"),
]
for a, b, c in comparisons:
    cells = table2.add_row().cells
    cells[0].text = a
    cells[1].text = b
    cells[2].text = c

doc.add_heading("5. Key Similarity", level=1)
doc.add_paragraph(
    "Both are systems of differential equations that describe how populations or groups "
    "change over time. Both use parameters to represent rates of important processes and "
    "can be used to study dynamic behavior rather than only a single point in time."
)

doc.add_heading("6. Key Difference to Remember", level=1)
p = doc.add_paragraph()
r = p.add_run("Lotka–Volterra: ")
r.bold = True
p.add_run("focuses on interaction between biological populations, especially predator and prey.")
p = doc.add_paragraph()
r = p.add_run("SIR: ")
r.bold = True
p.add_run("focuses on movement of people between disease-related compartments: susceptible, infected, and recovered.")

doc.add_heading("7. Exam-Friendly Summary", level=1)
doc.add_paragraph(
    "Lotka–Volterra models predator–prey population dynamics using two coupled differential "
    "equations. SIR models infectious disease spread using three coupled differential "
    "equations. In Lotka–Volterra, the interaction term xy represents encounters between "
    "predators and prey; in SIR, SI/N represents interactions that can produce new infections. "
    "Both are commonly presented as deterministic mathematical models."
)

path = "Lotka_Volterra_vs_SIR_Comparison.docx"
doc.save(path)
path
