import json

from recipie import recipie, recipies

from production_track import production_track


pt = production_track()
pt.purchase("Ferrogel",400,100)
print(pt.bulk_build_calculation(build_reqs=[{"Name":'Ferrogel',"Quantity":(1200)}]))
pt.print_report()
