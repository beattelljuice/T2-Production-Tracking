import math

class recipie:
    def __init__(self, name, items_per_run,ME=0,SB=0,ingredients=[]):
        self.name = name
        self.items_per_run = items_per_run
        self.ingredients = ingredients
        self.blueprint_me = ME
        self.structure_bonus = SB
        self.total_reduction = (1-ME)*(1-SB)

    # add ingredients of a single run
    def add_ingredient(self, ingredient_name, ingredient_quantity):
        self.ingredients.append({"Name": ingredient_name, "Quantity": ingredient_quantity})

    def return_reqs(self, *, runs=None, items=None):
        # exactly one of runs/items must be provided
        if (runs is None) == (items is None):
            raise ValueError("Provide exactly one of 'runs' or 'items'.")

        factor = runs if runs is not None else (items / self.items_per_run)

        # return a NEW scaled list; do not mutate the stored recipe
        return [
            {"Name": ing["Name"], "Quantity": math.ceil(ing["Quantity"] * factor * self.total_reduction)}
            for ing in self.ingredients
        ]

    def return_items_per_run(self):
        return self.items_per_run
    def return_reqs_run(self,runs):
        return self.return_reqs(runs=runs)

    def return_reqs_items(self, items):
        return self.return_reqs(items=items)

    def __repr__(self):
        return self.return_reqs_run(1)

    def __str__(self):
        return str(self.return_reqs_run(1))

Reaction_SB = 0.022
Reaction_ME = 0

def _mk(name, opr, ings):
    return (lambda ME=Reaction_ME, SB=Reaction_SB: recipie(name, opr, ME=ME, SB=SB,
                                      ingredients=[{'Name': n, 'Quantity': q} for n, q in ings]))

# recipies = {
#     'Reactions': {
#         'T2': {
#             'Simple': {
#                 'Caesarium Cadmide': (lambda _n='Caesarium Cadmide', _o=200, _i=[('Cadmium', 100), ('Caesium', 100), ('Oxygen Fuel Block', 5)]: _mk(_n, _o, _i)),
#                 'Carbon Fiber': (lambda _n='Carbon Fiber', _o=200, _i=[('Evaporite Deposits', 100), ('Hydrocarbons', 100), ('Hydrogen Fuel Block', 5)]: _mk(_n, _o, _i)),
#                 'Carbon Polymers': (lambda _n='Carbon Polymers', _o=200, _i=[('Helium Fuel Block', 5), ('Hydrocarbons', 100), ('Silicates', 100)]: _mk(_n, _o, _i)),
#                 'Ceramic Powder': (lambda _n='Ceramic Powder', _o=200, _i=[('Evaporite Deposits', 100), ('Hydrogen Fuel Block', 5), ('Silicates', 100)]: _mk(_n, _o, _i)),
#                 'Crystallite Alloy': (lambda _n='Crystallite Alloy', _o=200, _i=[('Cadmium', 100), ('Cobalt', 100), ('Helium Fuel Block', 5)]: _mk(_n, _o, _i)),
#                 'Dysporite': (lambda _n='Dysporite', _o=200, _i=[('Dysprosium', 100), ('Helium Fuel Block', 5), ('Mercury', 100)]: _mk(_n, _o, _i)),
#                 'Fernite Alloy': (lambda _n='Fernite Alloy', _o=200, _i=[('Hydrogen Fuel Block', 5), ('Scandium', 100), ('Vanadium', 100)]: _mk(_n, _o, _i)),
#                 'Ferrofluid': (lambda _n='Ferrofluid', _o=200, _i=[('Dysprosium', 100), ('Hafnium', 100), ('Hydrogen Fuel Block', 5)]: _mk(_n, _o, _i)),
#                 'Fluxed Condensates': (lambda _n='Fluxed Condensates', _o=200, _i=[('Neodymium', 100), ('Oxygen Fuel Block', 5), ('Thulium', 100)]: _mk(_n, _o, _i)),
#                 'Hexite': (lambda _n='Hexite', _o=200, _i=[('Chromium', 100), ('Nitrogen Fuel Block', 5), ('Platinum', 100)]: _mk(_n, _o, _i)),
#                 'Hyperflurite': (lambda _n='Hyperflurite', _o=200, _i=[('Nitrogen Fuel Block', 5), ('Promethium', 100), ('Vanadium', 100)]: _mk(_n, _o, _i)),
#                 'Neo Mercurite': (lambda _n='Neo Mercurite', _o=200, _i=[('Helium Fuel Block', 5), ('Mercury', 100), ('Neodymium', 100)]: _mk(_n, _o, _i)),
#                 'Oxy-Organic Solvents': (lambda _n='Oxy-Organic Solvents', _o=10, _i=[('Atmospheric Gases', 2000), ('Hydrocarbons', 2000), ('Oxygen Fuel Block', 5)]: _mk(_n, _o, _i)),
#                 'Promethium Mercurite': (lambda _n='Promethium Mercurite', _o=200, _i=[('Helium Fuel Block', 5), ('Mercury', 100), ('Promethium', 100)]: _mk(_n, _o, _i)),
#                 'Prometium': (lambda _n='Prometium', _o=200, _i=[('Cadmium', 100), ('Oxygen Fuel Block', 5), ('Promethium', 100)]: _mk(_n, _o, _i)),
#                 'Rolled Tungsten Alloy': (lambda _n='Rolled Tungsten Alloy', _o=200, _i=[('Nitrogen Fuel Block', 5), ('Platinum', 100), ('Tungsten', 100)]: _mk(_n, _o, _i)),
#                 'Silicon Diborite': (lambda _n='Silicon Diborite', _o=200, _i=[('Evaporite Deposits', 100), ('Oxygen Fuel Block', 5), ('Silicates', 100)]: _mk(_n, _o, _i)),
#                 'Solerium': (lambda _n='Solerium', _o=200, _i=[('Caesium', 100), ('Chromium', 100), ('Oxygen Fuel Block', 5)]: _mk(_n, _o, _i)),
#                 'Sulfuric Acid': (lambda _n='Sulfuric Acid', _o=200, _i=[('Atmospheric Gases', 100), ('Evaporite Deposits', 100), ('Nitrogen Fuel Block', 5)]: _mk(_n, _o, _i)),
#                 'Thermosetting Polymer': (lambda _n='Thermosetting Polymer', _o=200, _i=[('Atmospheric Gases', 100), ('Oxygen Fuel Block', 5), ('Silicates', 100)]: _mk(_n, _o, _i)),
#                 'Thulium Hafnite': (lambda _n='Thulium Hafnite', _o=200, _i=[('Hafnium', 100), ('Hydrogen Fuel Block', 5), ('Thulium', 100)]: _mk(_n, _o, _i)),
#                 'Titanium Chromide': (lambda _n='Titanium Chromide', _o=200, _i=[('Chromium', 100), ('Oxygen Fuel Block', 5), ('Titanium', 100)]: _mk(_n, _o, _i)),
#                 'Vanadium Hafnite': (lambda _n='Vanadium Hafnite', _o=200, _i=[('Hafnium', 100), ('Hydrogen Fuel Block', 5), ('Vanadium', 100)]: _mk(_n, _o, _i)),
#             },
#             'Composite': {
#                 'Crystalline Carbonide': (lambda _n='Crystalline Carbonide', _o=10000, _i=[('Carbon Polymers', 100), ('Crystallite Alloy', 100), ('Helium Fuel Block', 5)]: _mk(_n, _o, _i)),
#                 'Fermionic Condensates': (lambda _n='Fermionic Condensates', _o=200, _i=[('Caesarium Cadmide', 100), ('Dysporite', 100), ('Fluxed Condensates', 100), ('Helium Fuel Block', 5), ('Prometium', 100)]: _mk(_n, _o, _i)),
#                 'Fernite Carbide': (lambda _n='Fernite Carbide', _o=10000, _i=[('Ceramic Powder', 100), ('Fernite Alloy', 100), ('Hydrogen Fuel Block', 5)]: _mk(_n, _o, _i)),
#                 'Ferrogel': (lambda _n='Ferrogel', _o=400, _i=[('Ferrofluid', 100), ('Hexite', 100), ('Hydrogen Fuel Block', 5), ('Hyperflurite', 100), ('Prometium', 100)]: _mk(_n, _o, _i)),
#                 'Fullerides': (lambda _n='Fullerides', _o=3000, _i=[('Carbon Polymers', 100), ('Nitrogen Fuel Block', 5), ('Platinum Technite', 100)]: _mk(_n, _o, _i)),
#                 'Hypersynaptic Fibers': (lambda _n='Hypersynaptic Fibers', _o=750, _i=[('Dysporite', 100), ('Oxygen Fuel Block', 5), ('Solerium', 100), ('Vanadium Hafnite', 100)]: _mk(_n, _o, _i)),
#                 'Nanotransistors': (lambda _n='Nanotransistors', _o=1500, _i=[('Neo Mercurite', 100), ('Nitrogen Fuel Block', 5), ('Platinum Technite', 100), ('Sulfuric Acid', 100)]: _mk(_n, _o, _i)),
#                 'Nonlinear Metamaterials': (lambda _n='Nonlinear Metamaterials', _o=300, _i=[('Ferrofluid', 100), ('Nitrogen Fuel Block', 5), ('Titanium Chromide', 100)]: _mk(_n, _o, _i)),
#                 'Phenolic Composites': (lambda _n='Phenolic Composites', _o=2200, _i=[('Caesarium Cadmide', 100), ('Oxygen Fuel Block', 5), ('Silicon Diborite', 100), ('Vanadium Hafnite', 100)]: _mk(_n, _o, _i)),
#                 'Photonic Metamaterials': (lambda _n='Photonic Metamaterials', _o=300, _i=[('Crystallite Alloy', 100), ('Oxygen Fuel Block', 5), ('Thulium Hafnite', 100)]: _mk(_n, _o, _i)),
#                 'Plasmonic Metamaterials': (lambda _n='Plasmonic Metamaterials', _o=300, _i=[('Fernite Alloy', 100), ('Hydrogen Fuel Block', 5), ('Neo Mercurite', 100)]: _mk(_n, _o, _i)),
#                 'Pressurized Oxidizers': (lambda _n='Pressurized Oxidizers', _o=200, _i=[('Carbon Polymers', 200), ('Oxy-Organic Solvents', 1), ('Sulfuric Acid', 200)]: _mk(_n, _o, _i)),
#                 'Reinforced Carbon Fiber': (lambda _n='Reinforced Carbon Fiber', _o=200, _i=[('Carbon Fiber', 200), ('Oxy-Organic Solvents', 1), ('Thermosetting Polymer', 200)]: _mk(_n, _o, _i)),
#                 'Sylramic Fibers': (lambda _n='Sylramic Fibers', _o=6000, _i=[('Ceramic Powder', 100), ('Helium Fuel Block', 5), ('Hexite', 100)]: _mk(_n, _o, _i)),
#                 'Terahertz Metamaterials': (lambda _n='Terahertz Metamaterials', _o=300, _i=[('Helium Fuel Block', 5), ('Promethium Mercurite', 100), ('Rolled Tungsten Alloy', 100)]: _mk(_n, _o, _i)),
#                 'Titanium Carbide': (lambda _n='Titanium Carbide', _o=10000, _i=[('Oxygen Fuel Block', 5), ('Silicon Diborite', 100), ('Titanium Chromide', 100)]: _mk(_n, _o, _i)),
#                 'Tungsten Carbide': (lambda _n='Tungsten Carbide', _o=20, _i=[('Rolled Tungsten Alloy', 100), ('Sulfuric Acid', 100)]: _mk(_n, _o, _i)),
#                 'Tungsten Carbide': (lambda _n='Tungsten Carbide', _o=10000, _i=[('Nitrogen Fuel Block', 5), ('Rolled Tungsten Alloy', 100), ('Sulfuric Acid', 100)]: _mk(_n, _o, _i)),
#             }
#         }
#     }
# }
recipies ={}
recipies['Reactions'] = {
                'Caesarium Cadmide': (lambda _n='Caesarium Cadmide', _o=200, _i=[('Cadmium', 100), ('Caesium', 100), ('Oxygen Fuel Block', 5)]: _mk(_n, _o, _i)),
                'Carbon Fiber': (lambda _n='Carbon Fiber', _o=200, _i=[('Evaporite Deposits', 100), ('Hydrocarbons', 100), ('Hydrogen Fuel Block', 5)]: _mk(_n, _o, _i)),
                'Carbon Polymers': (lambda _n='Carbon Polymers', _o=200, _i=[('Helium Fuel Block', 5), ('Hydrocarbons', 100), ('Silicates', 100)]: _mk(_n, _o, _i)),
                'Ceramic Powder': (lambda _n='Ceramic Powder', _o=200, _i=[('Evaporite Deposits', 100), ('Hydrogen Fuel Block', 5), ('Silicates', 100)]: _mk(_n, _o, _i)),
                'Crystallite Alloy': (lambda _n='Crystallite Alloy', _o=200, _i=[('Cadmium', 100), ('Cobalt', 100), ('Helium Fuel Block', 5)]: _mk(_n, _o, _i)),
                'Dysporite': (lambda _n='Dysporite', _o=200, _i=[('Dysprosium', 100), ('Helium Fuel Block', 5), ('Mercury', 100)]: _mk(_n, _o, _i)),
                'Fernite Alloy': (lambda _n='Fernite Alloy', _o=200, _i=[('Hydrogen Fuel Block', 5), ('Scandium', 100), ('Vanadium', 100)]: _mk(_n, _o, _i)),
                'Ferrofluid': (lambda _n='Ferrofluid', _o=200, _i=[('Dysprosium', 100), ('Hafnium', 100), ('Hydrogen Fuel Block', 5)]: _mk(_n, _o, _i)),
                'Fluxed Condensates': (lambda _n='Fluxed Condensates', _o=200, _i=[('Neodymium', 100), ('Oxygen Fuel Block', 5), ('Thulium', 100)]: _mk(_n, _o, _i)),
                'Hexite': (lambda _n='Hexite', _o=200, _i=[('Chromium', 100), ('Nitrogen Fuel Block', 5), ('Platinum', 100)]: _mk(_n, _o, _i)),
                'Hyperflurite': (lambda _n='Hyperflurite', _o=200, _i=[('Nitrogen Fuel Block', 5), ('Promethium', 100), ('Vanadium', 100)]: _mk(_n, _o, _i)),
                'Neo Mercurite': (lambda _n='Neo Mercurite', _o=200, _i=[('Helium Fuel Block', 5), ('Mercury', 100), ('Neodymium', 100)]: _mk(_n, _o, _i)),
                'Oxy-Organic Solvents': (lambda _n='Oxy-Organic Solvents', _o=10, _i=[('Atmospheric Gases', 2000), ('Hydrocarbons', 2000), ('Oxygen Fuel Block', 5)]: _mk(_n, _o, _i)),
                'Promethium Mercurite': (lambda _n='Promethium Mercurite', _o=200, _i=[('Helium Fuel Block', 5), ('Mercury', 100), ('Promethium', 100)]: _mk(_n, _o, _i)),
                'Prometium': (lambda _n='Prometium', _o=200, _i=[('Cadmium', 100), ('Oxygen Fuel Block', 5), ('Promethium', 100)]: _mk(_n, _o, _i)),
                'Rolled Tungsten Alloy': (lambda _n='Rolled Tungsten Alloy', _o=200, _i=[('Nitrogen Fuel Block', 5), ('Platinum', 100), ('Tungsten', 100)]: _mk(_n, _o, _i)),
                'Silicon Diborite': (lambda _n='Silicon Diborite', _o=200, _i=[('Evaporite Deposits', 100), ('Oxygen Fuel Block', 5), ('Silicates', 100)]: _mk(_n, _o, _i)),
                'Solerium': (lambda _n='Solerium', _o=200, _i=[('Caesium', 100), ('Chromium', 100), ('Oxygen Fuel Block', 5)]: _mk(_n, _o, _i)),
                'Sulfuric Acid': (lambda _n='Sulfuric Acid', _o=200, _i=[('Atmospheric Gases', 100), ('Evaporite Deposits', 100), ('Nitrogen Fuel Block', 5)]: _mk(_n, _o, _i)),
                'Thermosetting Polymer': (lambda _n='Thermosetting Polymer', _o=200, _i=[('Atmospheric Gases', 100), ('Oxygen Fuel Block', 5), ('Silicates', 100)]: _mk(_n, _o, _i)),
                'Thulium Hafnite': (lambda _n='Thulium Hafnite', _o=200, _i=[('Hafnium', 100), ('Hydrogen Fuel Block', 5), ('Thulium', 100)]: _mk(_n, _o, _i)),
                'Titanium Chromide': (lambda _n='Titanium Chromide', _o=200, _i=[('Chromium', 100), ('Oxygen Fuel Block', 5), ('Titanium', 100)]: _mk(_n, _o, _i)),
                'Vanadium Hafnite': (lambda _n='Vanadium Hafnite', _o=200, _i=[('Hafnium', 100), ('Hydrogen Fuel Block', 5), ('Vanadium', 100)]: _mk(_n, _o, _i)),
                'Crystalline Carbonide': (lambda _n='Crystalline Carbonide', _o=10000, _i=[('Carbon Polymers', 100), ('Crystallite Alloy', 100), ('Helium Fuel Block', 5)]: _mk(_n, _o, _i)),
                'Fermionic Condensates': (lambda _n='Fermionic Condensates', _o=200, _i=[('Caesarium Cadmide', 100), ('Dysporite', 100), ('Fluxed Condensates', 100), ('Helium Fuel Block', 5), ('Prometium', 100)]: _mk(_n, _o, _i)),
                'Fernite Carbide': (lambda _n='Fernite Carbide', _o=10000, _i=[('Ceramic Powder', 100), ('Fernite Alloy', 100), ('Hydrogen Fuel Block', 5)]: _mk(_n, _o, _i)),
                'Ferrogel': (lambda _n='Ferrogel', _o=400, _i=[('Ferrofluid', 100), ('Hexite', 100), ('Hydrogen Fuel Block', 5), ('Hyperflurite', 100), ('Prometium', 100)]: _mk(_n, _o, _i)),
                'Fullerides': (lambda _n='Fullerides', _o=3000, _i=[('Carbon Polymers', 100), ('Nitrogen Fuel Block', 5), ('Platinum Technite', 100)]: _mk(_n, _o, _i)),
                'Hypersynaptic Fibers': (lambda _n='Hypersynaptic Fibers', _o=750, _i=[('Dysporite', 100), ('Oxygen Fuel Block', 5), ('Solerium', 100), ('Vanadium Hafnite', 100)]: _mk(_n, _o, _i)),
                'Nanotransistors': (lambda _n='Nanotransistors', _o=1500, _i=[('Neo Mercurite', 100), ('Nitrogen Fuel Block', 5), ('Platinum Technite', 100), ('Sulfuric Acid', 100)]: _mk(_n, _o, _i)),
                'Nonlinear Metamaterials': (lambda _n='Nonlinear Metamaterials', _o=300, _i=[('Ferrofluid', 100), ('Nitrogen Fuel Block', 5), ('Titanium Chromide', 100)]: _mk(_n, _o, _i)),
                'Phenolic Composites': (lambda _n='Phenolic Composites', _o=2200, _i=[('Caesarium Cadmide', 100), ('Oxygen Fuel Block', 5), ('Silicon Diborite', 100), ('Vanadium Hafnite', 100)]: _mk(_n, _o, _i)),
                'Photonic Metamaterials': (lambda _n='Photonic Metamaterials', _o=300, _i=[('Crystallite Alloy', 100), ('Oxygen Fuel Block', 5), ('Thulium Hafnite', 100)]: _mk(_n, _o, _i)),
                'Plasmonic Metamaterials': (lambda _n='Plasmonic Metamaterials', _o=300, _i=[('Fernite Alloy', 100), ('Hydrogen Fuel Block', 5), ('Neo Mercurite', 100)]: _mk(_n, _o, _i)),
                'Pressurized Oxidizers': (lambda _n='Pressurized Oxidizers', _o=200, _i=[('Carbon Polymers', 200), ('Oxy-Organic Solvents', 1), ('Sulfuric Acid', 200)]: _mk(_n, _o, _i)),
                'Reinforced Carbon Fiber': (lambda _n='Reinforced Carbon Fiber', _o=200, _i=[('Carbon Fiber', 200), ('Oxy-Organic Solvents', 1), ('Thermosetting Polymer', 200)]: _mk(_n, _o, _i)),
                'Sylramic Fibers': (lambda _n='Sylramic Fibers', _o=6000, _i=[('Ceramic Powder', 100), ('Helium Fuel Block', 5), ('Hexite', 100)]: _mk(_n, _o, _i)),
                'Terahertz Metamaterials': (lambda _n='Terahertz Metamaterials', _o=300, _i=[('Helium Fuel Block', 5), ('Promethium Mercurite', 100), ('Rolled Tungsten Alloy', 100)]: _mk(_n, _o, _i)),
                'Titanium Carbide': (lambda _n='Titanium Carbide', _o=10000, _i=[('Oxygen Fuel Block', 5), ('Silicon Diborite', 100), ('Titanium Chromide', 100)]: _mk(_n, _o, _i)),
                'Tungsten Carbide': (lambda _n='Tungsten Carbide', _o=20, _i=[('Rolled Tungsten Alloy', 100), ('Sulfuric Acid', 100)]: _mk(_n, _o, _i)),
                'Tungsten Carbide': (lambda _n='Tungsten Carbide', _o=10000, _i=[('Nitrogen Fuel Block', 5), ('Rolled Tungsten Alloy', 100), ('Sulfuric Acid', 100)]: _mk(_n, _o, _i)),
    'Platinum Technite': (lambda _n='Tungsten Carbide', _o=200,
                                _i=[('Nitrogen Fuel Block', 5), ('Platinum', 100),
                                    ('Technetium', 100)]: _mk(_n, _o, _i)),
}
recipies['Blueprints'] = {
                'Oxygen Fuel Block': (lambda _n='Oxygen Fuel Block', _o=40, _i=[('Enriched Uranium', 4), ('Oxygen', 22), ('Mechanical Parts', 4), ('Coolant', 9), ('Robotics', 1), ('Heavy Water', 170), ('Liquid Ozone', 350), ('Strontium Clathrates', 20), ('Oxygen Isotopes', 450)]: _mk(_n, _o, _i)),
    'TIP': (lambda _n='TIP', _o=100,
                                 _i=[('TPC1', 10), ('TPC2', 20)]: _mk(_n, _o, _i)),
}
