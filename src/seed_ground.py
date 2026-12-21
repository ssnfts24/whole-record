"""Seed ground for the Whole Record datapack (Tranche 2).

Two kinds of cloth, kept apart on purpose:

1. SYNTHETIC — Mara (keeper) and Pell (companion), and their invented
   market-garden planner. Written for this entry; no real person,
   record, or project appears here.
2. CROSSED LIBRARY ITEMS — real items from the house library's public
   shelves 22 (Farming and Food) and 17 (The Natural World), admitted
   one by one through the provenance screen in PROVENANCE.md: every
   item below is sourced to a public-domain U.S. government work
   (USDA / NOAA / USGS). The crossed list, with each item's source,
   is published so anyone can check the ground is what we say it is.

The demo decisions Mara teaches are made against this ground: when to
start the garden's work, and what goes in first.
"""

from __future__ import annotations

KEEPER = "Mara"
COMPANION = "Pell"

# Mara's standing project facts (synthetic). These seed the record's
# sections as private candidates and standing shared facts per the
# layout in meko_layout.py.
PROJECT_FACTS = [
    ("identity", "Pell is Mara's companion for the market-garden planner."),
    ("identity", "Pell speaks plainly and keeps every promise it makes in writing."),
    ("goods", "A brass watering key, carried from the first day."),
    ("goods", "A seed ledger with forty-one rows, one for every bed."),
    ("cards", "First Card: the gate card, drawn the day Pell was seated."),
    ("honours", "Keeper of the North Bed, earned by a full season of true records."),
    ("voice", "Pell greets the keeper by name and says what it is doing before it does it."),
]

# The decision Agent A teaches in the proof (design section 2 + V4):
# it lives on two shelves at once, so it carries a junction entry.
TEACH_DECISION = (
    "Pell's home screen always shows the day first; never open on a menu, "
    "because the day is the reason the screen exists."
)
TEACH_SHELVES = ("shelf:project", "shelf:garden")

# A second standing decision, already keeper-promoted before the demo
# opens (the record is not empty when the film starts).
STANDING_DECISION = (
    "Every shared note names who wrote it and when, through every copy, "
    "without exception."
)

LIBRARY_ITEMS = [
 {
  "shelf": 22,
  "id": "farm-hardiness-zones-frost",
  "title": "Hardiness zones and frost dates: two different tools",
  "label": "FACT",
  "source": "USDA Agricultural Research Service, 2023 Plant Hardiness Zone Map: 13 zones, 10-degree Fahrenheit zones split into 5-degree half-zones, based on 1991-2020 average annual extreme minimum temperature (verified in this run).",
  "body": "The USDA Plant Hardiness Zone Map, current edition released in 2023, divides the United States and its territories into 13 zones based on the average annual extreme minimum winter temperature over 1991 to 2020 - in plain terms, the average coldest night of the year. Each full zone spans 10 degrees Fahrenheit and is split into a and b half-zones of 5 degrees each, a being colder. Zones tell whether a perennial, shrub, or tree is likely to survive winter in a place; they do not tell when to sow annuals. For annual vegetables, use local last-spring and first-fall frost dates and the days-to-maturity on the packet. A zone is a 30-year average, not a promise for any one winter."
 },
 {
  "shelf": 22,
  "id": "farm-canning-acid-line",
  "title": "Home canning: pH 4.6 decides water bath or pressure canner",
  "label": "FACT",
  "source": "USDA Complete Guide to Home Canning / National Center for Home Food Preservation, via Penn State and Virginia Cooperative Extension (verified in this run): high-acid pH 4.6 or below, water bath 212F; low-acid above 4.6, pressure canner reaching 240F.",
  "body": "One number decides the canner: pH 4.6. Foods at pH 4.6 or below are high-acid - most fruits, jams and jellies, and properly pickled products - and may be processed in a boiling-water bath at 212 degrees Fahrenheit (100 degrees Celsius) at sea level, because that acidity will not support germination of Clostridium botulinum spores. Foods above pH 4.6 are low-acid - plain vegetables, meats, poultry, seafood, and soups - and must be processed in a pressure canner, the only home method that reaches 240 degrees Fahrenheit (116 degrees Celsius), the temperature needed to destroy those spores; boiling water alone cannot reach it, however long it boils. Always use a tested recipe for the food, jar size, and altitude in hand, from the USDA guide or the National Center for Home Food Preservation - never an untested family or internet recipe for low-acid foods. General information only, not a substitute for the tested recipe."
 },
 {
  "shelf": 22,
  "id": "farm-eggs-storage",
  "title": "Eggs in the fridge: shell eggs 3 to 5 weeks at 40 degrees or below",
  "label": "FACT",
  "source": "USDA FSIS / FDA Refrigerator and Freezer Storage Chart and FoodSafety.gov Cold Food Storage Chart (verified in this run): shell eggs 3 to 5 weeks, raw whites or yolks 2 to 4 days, hard-cooked eggs 1 week, fridge at 40F or below.",
  "body": "Keep shell eggs in their original carton on an inside shelf of the refrigerator - not in the door, where temperature swings most - at 40 degrees Fahrenheit or below. For best quality use shell eggs within 3 to 5 weeks of purchase; the sell-by date usually falls inside that window. Once cracked out, the clock shortens sharply: raw egg whites or yolks keep only 2 to 4 days refrigerated, and hard-cooked eggs, peeled or in the shell, keep 1 week. Do not freeze eggs in the shell. A cold egg left out can sweat, so refrigerate promptly and do not leave refrigerated eggs out more than 2 hours. These are storage times for sound, refrigerated eggs; cracked, dirty, or off-smelling eggs should be discarded. General information only."
 },
 {
  "shelf": 17,
  "id": "nat-tides-and-moon",
  "title": "Tides: the sea answering the Moon",
  "label": "FACT",
  "source": "NOAA National Ocean Service, Tides and Water Levels (public domain US government guidance); standard astronomy",
  "body": "Tides are the regular rise and fall of sea level caused mainly by the Moon's gravity pulling differently on the near and far sides of the Earth, with the Sun adding a smaller pull. Most coasts get two high tides and two low tides a day (semidiurnal), each high tide about 12 hours and 25 minutes after the last, because the Moon moves on in its orbit while the Earth turns. When the Sun, Moon, and Earth line up at new and full moon, the pulls add and tides are largest — spring tides. When the Sun and Moon pull at right angles at the quarter moons, tides are smallest — neap tides. Springs and neaps alternate about every 14.8 days, half the roughly 29.5-day lunar month. Local geography can greatly amplify tides: the Bay of Fundy in Canada has the world's largest tidal range, up to about 16 metres."
 },
 {
  "shelf": 17,
  "id": "nat-three-rock-types",
  "title": "The three families of rock, and the rock cycle",
  "label": "FACT",
  "source": "USGS, Rocks and the Rock Cycle (public domain US government guidance); standard geology",
  "body": "All rock belongs to one of three families. Igneous rock forms when molten rock cools and solidifies: granite slowly underground, basalt quickly at the surface. Sedimentary rock forms when layers of sand, mud, shells, or other sediment are buried and pressed and cemented together: sandstone from sand, limestone largely from shells and marine remains, shale from mud. Metamorphic rock forms when existing rock is changed by heat and pressure without melting: limestone becomes marble, shale becomes slate and then schist, sandstone becomes quartzite. The rock cycle joins them: any rock can be weathered into sediment, buried into sedimentary rock, heated into metamorphic rock, melted into magma, and cooled again into igneous rock. Fossils are found almost entirely in sedimentary rock, because melting and strong metamorphism destroy them."
 },
 {
  "shelf": 17,
  "id": "nat-volcano-shapes",
  "title": "Volcano shapes: shield, stratovolcano, and cinder cone",
  "label": "FACT",
  "source": "USGS Volcano Hazards Program (public domain US government guidance); standard volcanology",
  "body": "A volcano's shape tells how its lava behaves. Shield volcanoes are broad and gently sloped, built by many flows of runny, low-viscosity basalt lava that travel far before cooling; Mauna Loa in Hawaii is the classic example, and shield volcanoes are the largest volcanoes on Earth. Stratovolcanoes (composite volcanoes) are steep cones built of alternating layers of lava and ash from thicker, stickier magma; they erupt more explosively — Mount St. Helens and Mount Fuji are examples. Cinder cones are the smallest common type, steep piles of loose cinders and ash thrown out in short eruptions, usually only a few hundred metres high. Very large eruptions of runny lava can also leave a caldera, a broad collapsed crater, when the ground sinks into an emptied magma chamber, as at Yellowstone."
 },
 {
  "shelf": 17,
  "id": "nat-water-cycle",
  "title": "The water cycle: the same water, round and round",
  "label": "FACT",
  "source": "Standard earth science (USGS Water Science School record): oceans hold about 96.5 percent of Earth's water; the cycle is driven by the sun.",
  "body": "Earth's water is never used up; it moves in a circle driven by the sun. Heat evaporates water from oceans, lakes, soil, and leaves (plants release water vapour too, called transpiration). The vapour rises, cools, and condenses into cloud droplets. When droplets grow heavy they fall as precipitation - rain, snow, sleet, or hail. On land the water soaks into the ground, runs off into streams and rivers, gathers in lakes, or freezes into ice, and gravity carries surface and groundwater back toward the sea, where evaporation begins again. About 96.5 percent of all Earth's water sits in the oceans, which is why the sea is the cycle's great reservoir; only a small share is fresh water on land, and a smaller share still is easy to reach in rivers, lakes, and shallow ground. Nothing is created or destroyed in the cycle - the water in a local creek has been ocean, cloud, and rain many times before."
 },
 {
  "shelf": 17,
  "id": "nat-pacific-salmon-five",
  "title": "The five Pacific salmon of North America",
  "label": "FACT",
  "source": "NOAA Fisheries / US Fish and Wildlife Service record verified in this run (Pacific Salmon, Fishery Leaflet 14; Washington State of Salmon): five species in genus Oncorhynchus - Chinook, coho, sockeye, pink, chum; all anadromous.",
  "body": "Five species of Pacific salmon live along North America's Pacific coast, all in the genus Oncorhynchus. Chinook (also called king) are the largest; coho (silver) are close behind in size and prized by fishers; sockeye (red) feed heavily on tiny water animals and turn deep red at spawning; pink (humpback) are the smallest and most abundant; and chum (dog, or keta) range widely and spawn low in the rivers. All five are anadromous: they hatch in fresh water, migrate to the ocean to grow, and return to the stream where they were born to spawn - most die after spawning once, and their bodies feed the stream, the forest, bears, eagles, and the next generation of fish. Salmon are a foundation food for the whole Pacific Northwest coast, including Washington's rivers near the farm country: where salmon run, the land around the river is fed by the sea."
 }
]
