# This is a sample Python script.

# Press Shift+F10 to execute it or replace it with your code.
# Press Double Shift to search everywhere for classes, files, tool windows, actions, and settings.
import json

from recipie import recipie, recipies

from production_track import production_track
import inspect

pt = production_track()

def export_runnable_reactions():
    valid_recipies = []
    missing_stock = []
    for r in recipies["Reactions"]:
        units_per_run = inspect.signature(recipies["Reactions"][r]).parameters['_o'].default
        # print(f"UPR: {units_per_run}")
        rec_res = pt.predict_build_cost(r, units_per_run)
        if rec_res['success'] == True:
            valid_recipies += [{"item_name": r, "unit_value": rec_res["unit_value"]}]
        else:
            for item in rec_res['missing_stock']:
                if not item["item_name"] in missing_stock:
                    missing_stock.append(item["item_name"])
    print("Missing these items:")
    for i in missing_stock:
        print(f"{i}")
    # print(valid_recipies)
    pt._to_csv(valid_recipies,"produceable_reactions_LATEST.csv")
# Alliance Moongoo purchase 08/10/2025
# pt.bulk_purchase([
#     ["Hydrocarbons", 1637919, 657.367807187309],
#     ["Evaporite Deposits", 1546608, 400.655960526439],
#     ["Silicates", 1482006, 436.567994417506],
#     ["Atmospheric Gases", 1120371, 388.027553004305],
# ])

pt.bulk_purchase([
    ["Hydrocarbons", 2058362, 532.678217708916],
    ["Evaporite Deposits", 1878858, 305.616955893475],
    ["Silicates", 1839023, 274.062281025051],
    ["Atmospheric Gases", 1429645, 382.848677599407],
])

# Purchased Minerals of buster
pt.bulk_purchase([
    ["Isogen", 1382792, 287.128774770192],
    ["Megacyte", 1589, 3305.6857972736],
    ["Mexallon", 761625, 60.8805624698216],
    ["Morphite", 10041, 20710.3206576177],
    ["Nocxium", 155101, 1105.90889379229],
    ["Pyerite", 1570605, 32.0380139332288],
    ["Tritanium", 2232105, 3.908656224291],
    ["Zydrine", 1854, 1519.00384071972],
])

# UNS Moongoo purchase 17/10/2025
pt.bulk_purchase([
    ["Atmospheric Gases", 220624, 282.467660475853],
    ["Cadmium", 112828, 6028.90388283349],
    ["Chromium", 96185, 6976.31700311693],
    ["Evaporite Deposits", 198498, 335.643783087024],
    ["Hydrocarbons", 295321, 596.353140182527],
    ["Platinum", 57309, 6892.40605734517],
    ["Silicates", 19552, 368.134881856786],
    ["Titanium", 81243, 953.072230579666],
    ["Vanadium", 1417, 2292.91537864682],
])

# Mined an r64 18/10
pt.bulk_mine([
    ["Chromium", 14077, 6267.3287546631],
    ["Evaporite Deposits", 27997, 301.968106198373],
    ["Neodymium", 30750, 50924.2381184713],
    ["Tungsten", 27997, 1315.19210016713],
])

# transported some minerals over purchased from someone ( dont remember )
pt.bulk_purchase([
    ["Isogen", 1056652, 274.870789982279],
    ["Megacyte", 4578, 3198.2045842844],
    ["Mexallon", 650350, 58.8804982304674],
    ["Morphite", 5966, 20022.2233455618],
    ["Pyerite", 1424001, 31.2061289470472],
    ["Tritanium", 716966, 3.79931721390171],
    ["Zydrine", 7014, 1426.97360146543],
])

# Mined R64 THe other week
pt.mine_item("Atmospheric Gases",13283,262.30)
pt.mine_item("Cobalt",13283,876.30)
pt.mine_item("Dysprosium",14612,60410.00)
pt.mine_item("Vanadium",6641,2170.00)

# Mined ice accum 17/10
# Ice in O-I
# Some of this ice was purchased
pt.mine_item("Compressed Gelidus",(916-594),440000.00)
pt.mine_item("Compressed Glare Crust",(1728-841),290000.00)

# Reprocessed Leftovers in Q-U
pt.mine_item("Liquid Ozone",419217,135.30)
pt.mine_item("Heavy Water",884196,102.60)

# Ice in Rorqual
# pt.mine_item("Compressed Dark Glitter",166,507200.00)
pt.mine_item("Compressed Glare Crust",119,290000.00)
# pt.mine_item("Compressed Thick Blue Ice",572,307500.00)

# Ice in W-4
# pt.mine_item("Compressed Dark Glitter",4,507200.00)
# pt.mine_item("Compressed Thick Blue Ice",657,307500.00)

# Isotopes in O-I
pt.mine_item("Oxygen Isotopes",1003052,860.00)

# Ice in Q-U
# pt.mine_item("Compressed Thick Blue Ice",1518,307500.00)

# Ice bought off deamonic
pt.bulk_purchase([
    # 291 Not accounted for, most likely already refined
    ["Compressed Dark Glitter", (461-291), 497471.037080453],
    ["Compressed Gelidus", 594, 436378.102702151],
    ["Compressed Glare Crust", 841, 261826.861621291],
    # 2642 Not accounted for, most likely already refined
    ["Compressed Thick Blue Ice", (5389-2642), 327196.301406073],
])

# Built some fuel blocks so just balancing it
pt.purchase("Fuel Block Productants",309600,(19650.00*0.85))
pt.produce("Oxygen Fuel Block",309600,consumes=[{"Name":"Fuel Block Productants","Quantity":309600},])

pt.purchase("Fuel Block Productants",(60000+9531)-59031,(19650.00*0.85))
pt.produce("Oxygen Fuel Block",(60000+9531)-59031,consumes=[{"Name":"Fuel Block Productants","Quantity":(60000+9531)-59031},])

# Sold to turin
pt.sell_item("Oxygen Fuel Block",10500,19700)

# pt.produce("Prometium",62800)

pt.bulk_mine(
[["Compressed Dark Glitter",527, 507500.00],
    ["Compressed Gelidus", 138, 441000.00],
["Compressed Thick Blue Ice", 439, 307600.00],]
)

pt.bulk_purchase([
    ["Atmospheric Gases", 281234, 474.109411918481],
    ["Cadmium", 171496, 5828.91686163639],
    ["Chromium", 188092, 6386.42601714282],
    ["Evaporite Deposits", 395278, 379.19687763958],
    ["Hydrocarbons", 461346, 677.985524232948],
    ["Platinum", 170603, 6770.79005280905],
    ["Silicates", 304660, 341.576341129796],
    ["Titanium", 107814, 818.767917485223],
    ["Vanadium", 26051, 2136.66516996531],
])

pt.sell_item("Oxygen Fuel Block",213169,19780)
pt.sell_item("Oxygen Fuel Block",10500,19700)
pt.sell_item("Oxygen Fuel Block",16400,19700)
pt.sell_item("Oxygen Fuel Block",60000,16660.0299)

pt.bulk_purchase([
    ["Compressed Dark Glitter", 149, 410482.740098185],
    ["Compressed Thick Blue Ice", 192, 283531.623569637],
])

pt.bulk_purchase([
    ["Biocells", 2860, 9190.08879768452],
    ["Coolant", 18790, 12215.0118478876],
    ["Enriched Uranium", 2300, 12694.0319203538],
])

pt.bulk_purchase([
    ["Hydrogen Fuel Block", 4333, 21000],
    ["Nitrogen Fuel Block", 4333, 21000],
    ["Helium Fuel Block", 4333, 21000],
])

pt.produce("Silicon Diborite",1600)
pt.produce("Silicon Diborite",1600)
pt.produce("Silicon Diborite",1600)
pt.produce("Silicon Diborite",1600)

pt.produce("Oxy-Organic Solvents",80)
pt.produce("Oxy-Organic Solvents",80)
pt.produce("Oxy-Organic Solvents",80)
pt.produce("Oxy-Organic Solvents",80)
pt.produce("Oxy-Organic Solvents",80)

pt.produce("Hexite",2400)
pt.produce("Hexite",2400)
pt.produce("Hexite",2400)
pt.produce("Hexite",2400)
pt.produce("Hexite",2400)
pt.produce("Hexite",2400)
pt.produce("Hexite",2400)
pt.produce("Hexite",2400)
pt.produce("Hexite",2400)
pt.produce("Hexite",2400)

pt.produce("Rolled Tungsten Alloy",2400)
pt.produce("Rolled Tungsten Alloy",2400)
pt.produce("Rolled Tungsten Alloy",2400)
pt.produce("Rolled Tungsten Alloy",2400)
pt.produce("Rolled Tungsten Alloy",2400)

pt.produce("Titanium Chromide",2400)
pt.produce("Titanium Chromide",2400)
pt.produce("Titanium Chromide",2400)
pt.produce("Titanium Chromide",2400)
pt.produce("Titanium Chromide",2400)

pt.produce("Crystallite Alloy",2400)
pt.produce("Crystallite Alloy",2400)
pt.produce("Crystallite Alloy",2400)
pt.produce("Crystallite Alloy",2400)
pt.produce("Crystallite Alloy",2400)
pt.produce("Crystallite Alloy",2400)
pt.produce("Crystallite Alloy",2400)
pt.produce("Crystallite Alloy",2400)
pt.produce("Crystallite Alloy",2400)
pt.produce("Crystallite Alloy",2400)

pt.produce("Ceramic Powder",2400)
pt.produce("Ceramic Powder",2400)
pt.produce("Ceramic Powder",2400)
pt.produce("Ceramic Powder",2400)
pt.produce("Ceramic Powder",2400)

pt.produce("Carbon Polymers",2400)
pt.produce("Carbon Polymers",2400)
pt.produce("Carbon Polymers",2400)
pt.produce("Carbon Polymers",2400)
pt.produce("Carbon Polymers",2400)

pt.produce("Thermosetting Polymer",2400)
pt.produce("Thermosetting Polymer",2400)
pt.produce("Thermosetting Polymer",2400)
pt.produce("Thermosetting Polymer",2400)
pt.produce("Thermosetting Polymer",2400)

pt.produce("Sulfuric Acid",2400)
pt.produce("Sulfuric Acid",2400)
pt.produce("Sulfuric Acid",2400)
pt.produce("Sulfuric Acid",2400)
pt.produce("Sulfuric Acid",2400)

pt.produce("Silicon Diborite",2400)
pt.produce("Carbon Fiber",2400)
pt.produce("Carbon Fiber",2400)
pt.produce("Carbon Fiber",2400)
pt.produce("Carbon Fiber",2400)
pt.produce("Carbon Fiber",2400)



pt.print_report()
pt.export_stock_orders_as_csv()
pt.export_transaction_log_as_csv()
pt.export_stock_as_csv()
print(pt.predict_build_cost("Titanium Carbide",20000))
# export_runnable_reactions()
"""

# THIS SNIPPET OF CODE CHECKS ALL THE REACtIONS TO SEE WHAT WE CAN PRODUCE AND AT WHAT VALUE
# THIS NEEDS TO BE PASTED INTO THE PYTHON TERMINAL

import main
import recipie
import inspect
valid_recipies = []
for r in recipie.recipies["Reactions"]:
     units_per_run = inspect.signature(recipie.recipies["Reactions"][r]).parameters['_o'].default
     print(f"UPR: {units_per_run}")
     rec_res = main.pt.predict_build_cost(r,units_per_run)
     if rec_res['success']==True:
         valid_recipies += [{"item_name":r,"unit_value":rec_res["unit_value"]}]
print(valid_recipies)
"""
