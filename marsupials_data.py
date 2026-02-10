"""Structured data for the marsupials Streamlit experience."""

from __future__ import annotations

MARSUPIAL_ORDERS = {
    "Diprotodontia": {
        "summary": "The largest marsupial order, including kangaroos, koalas, possums, and wombats.",
        "regions": ["Australia", "New Guinea", "Nearby islands"],
        "traits": [
            "Forward-facing pouch opening in many species",
            "Two large lower incisors (the order's namesake)",
            "Diverse diets: folivores, grazers, browsers, nectar feeders",
        ],
    },
    "Dasyuromorphia": {
        "summary": "Carnivorous and insectivorous marsupials such as quolls, dunnarts, and the Tasmanian devil.",
        "regions": ["Australia", "New Guinea", "Tasmania"],
        "traits": [
            "Sharp teeth adapted for meat or insect diets",
            "Highly active hunters and scavengers",
            "Includes both tiny and medium-sized predators",
        ],
    },
    "Peramelemorphia": {
        "summary": "Bandicoots and bilbies, known for their pointed snouts and digging behavior.",
        "regions": ["Australia", "New Guinea"],
        "traits": [
            "Omnivorous foragers that dig for insects and roots",
            "Relatively short gestation with rapid development",
            "Many species threatened by habitat change and predators",
        ],
    },
    "Didelphimorphia": {
        "summary": "Primarily the American opossums, with broad adaptability across habitats.",
        "regions": ["North America", "Central America", "South America"],
        "traits": [
            "Prehensile tails in many species",
            "Some species exhibit thanatosis ('playing dead')",
            "Remarkably flexible, opportunistic diets",
        ],
    },
    "Paucituberculata": {
        "summary": "Shrew opossums of South America, small secretive species in montane habitats.",
        "regions": ["Andes (South America)"],
        "traits": [
            "Long snouts and tiny body size",
            "Insectivorous to omnivorous feeding",
            "Less studied than most other marsupial lineages",
        ],
    },
    "Microbiotheria": {
        "summary": "Represented by the monito del monte, a key species for marsupial biogeography.",
        "regions": ["Southern Chile", "Argentina"],
        "traits": [
            "Arboreal and nocturnal lifestyle",
            "Important seed disperser in temperate rainforests",
            "Provides evidence for ancient links between South America and Australasia",
        ],
    },
}

FEATURED_SPECIES = [
    {
        "name": "Red Kangaroo",
        "scientific": "Osphranter rufus",
        "order": "Diprotodontia",
        "size": "Largest living marsupial; males can exceed 85 kg",
        "habitat": "Arid and semi-arid Australian interior",
        "diet": "Grasses and forbs",
        "fact": "Can travel rapidly over long distances with energy-efficient hopping.",
        "status": "Least Concern",
    },
    {
        "name": "Koala",
        "scientific": "Phascolarctos cinereus",
        "order": "Diprotodontia",
        "size": "4-15 kg depending on region",
        "habitat": "Eucalyptus woodlands in eastern Australia",
        "diet": "Mostly eucalyptus leaves",
        "fact": "Specialized gut microbiome helps detoxify and digest eucalyptus compounds.",
        "status": "Vulnerable (regional variations)",
    },
    {
        "name": "Tasmanian Devil",
        "scientific": "Sarcophilus harrisii",
        "order": "Dasyuromorphia",
        "size": "Largest surviving carnivorous marsupial",
        "habitat": "Forests, coastal scrub, and farmland edges in Tasmania",
        "diet": "Carrion and small vertebrates",
        "fact": "Its powerful bite is among the strongest relative to body size in mammals.",
        "status": "Endangered",
    },
    {
        "name": "Eastern Quoll",
        "scientific": "Dasyurus viverrinus",
        "order": "Dasyuromorphia",
        "size": "0.7-2 kg",
        "habitat": "Tasmanian grasslands and forests",
        "diet": "Insects, small vertebrates, and carrion",
        "fact": "Mainland populations disappeared, but conservation reintroductions are underway.",
        "status": "Endangered (mainland extinct)",
    },
    {
        "name": "Greater Bilby",
        "scientific": "Macrotis lagotis",
        "order": "Peramelemorphia",
        "size": "0.8-2.5 kg",
        "habitat": "Deserts and spinifex grasslands",
        "diet": "Insects, seeds, bulbs, fungi",
        "fact": "Creates extensive burrow systems that influence desert soil ecology.",
        "status": "Vulnerable",
    },
    {
        "name": "Virginia Opossum",
        "scientific": "Didelphis virginiana",
        "order": "Didelphimorphia",
        "size": "2-6 kg",
        "habitat": "Urban, suburban, woodland, and wetland habitats",
        "diet": "Omnivorous: fruits, insects, carrion, eggs",
        "fact": "Famous for defensive behavior that resembles fainting.",
        "status": "Least Concern",
    },
    {
        "name": "Monito del Monte",
        "scientific": "Dromiciops gliroides",
        "order": "Microbiotheria",
        "size": "16-49 g",
        "habitat": "Temperate rainforest understory in southern South America",
        "diet": "Insects and fruit",
        "fact": "Represents an ancient lineage close to Australian marsupials.",
        "status": "Near Threatened",
    },
]

TIMELINE = [
    ("~125 million years ago", "Early metatherians diverge from eutherian mammals."),
    ("~80-65 million years ago", "Marsupial ancestors diversify across Gondwanan landmasses."),
    ("~45-30 million years ago", "Key Australasian lineages expand as Australia drifts northward."),
    ("Recent era", "Human activity, habitat loss, and invasive predators drive many declines."),
]
