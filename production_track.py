from recipie import recipies
import pickle
import csv
class production_track:
    def __init__(self):
        self.inventory = {}
        self.running_balance = 0
        self.inventory_snapshot = None
        self.transaction_log = []

    def take_snapshot(self):
        print("Snapshot Taken")
        self.inventory_snapshot = pickle.dumps(self.inventory)

    def load_snapshot(self):
        self.inventory = pickle.loads(self.inventory_snapshot)
        print("Loaded from snapshot")
    def initialise_item(self,item_name):
        if item_name not in self.inventory:
            self.inventory[item_name] = {
                "name"  : item_name,
                "stock" : []
            }
    def _to_csv(self,data,filename):
        with open(filename, mode="w",newline='') as csv_file:
            writer = csv.DictWriter(csv_file, fieldnames=data[0].keys())
            writer.writeheader()
            writer.writerows(data)
        print(f"✅ Data successfully written to {filename}")

    def export_stock_orders_as_csv(self):
        csv_data = []
        for i in self.inventory:
            for entry in self.inventory[i]['stock']:
                row = {'Item_name':i}
                row = row | entry
                csv_data += [row]
        self._to_csv(csv_data,"stock_orders_export_LATEST.csv")
    def export_stock_as_csv(self):
        # print(self.inventory)
        csv_data = []
        for i in self.inventory:
            csv_data += [self.get_item_stock(i)]
        self._to_csv(csv_data,"stock_export_LATEST.csv")

    def export_transaction_log_as_csv(self):
        self._to_csv(self.transaction_log,"transaction_log_export_LATEST.csv")


    def get_item_stock(self,item_name):
        # Returns total stock and "recent" stock
        # Recent stock is the stock entry selection dependant on FIFO FILO, ect (ordering of the array)

        total_quantity = 0
        total_value = 0
        for entry in self.inventory[item_name]["stock"]:
            total_quantity += entry["quantity"]
            total_value += entry["quantity"]*entry["cost_per_unit"]

        unique_stock_prices = len(self.inventory[item_name]["stock"])
        if unique_stock_prices > 0:
            recent_stock_entry = self.inventory[item_name]["stock"][0]
        else:
            recent_stock_entry = {'quantity': 0, 'cost_per_unit': 0}

        recent_quantity = recent_stock_entry["quantity"]
        recent_cpu = recent_stock_entry["cost_per_unit"]
        recent_value = recent_quantity*recent_quantity

        return {
            "Item_Name": item_name,
            "Total Value": total_value,
            "Total Quantity": total_quantity,
            "Recent Value": recent_value,
            "Recent Quantity": recent_quantity,
            "Recent CPU": recent_cpu,
            "Unique Prices": unique_stock_prices,

        }

    def get_item(self,item_name,quantity,cost_per_unit):
        self.initialise_item(item_name)

        self.inventory[item_name]["stock"].append(
            {
                "quantity": quantity,
                "cost_per_unit": cost_per_unit
            }
        )
    def remove_item(self,item_name,quantity):
        while quantity > 0:
            stock_res = self.get_item_stock(item_name)
            if stock_res["Recent Quantity"] <= quantity:
                self.inventory[item_name]["stock"].pop(0)
                quantity -= stock_res["Recent Quantity"]
            else:
                self.inventory[item_name]["stock"][0]["quantity"] -= quantity
                quantity = 0
        if True == True:
            pass
            # while item["Quantity"] > 0:
            #     stock_res = self.get_item_stock(item["Name"])
            #     if stock_res["Recent Quantity"] <= item["Quantity"]:
            #         stock_consumed.append(
            #             {
            #                 "Name": item["Name"],
            #                 "Quantity": stock_res["Recent Quantity"],
            #                 "Cost": stock_res["Recent CPU"]
            #             }
            #         )
            #
            #         self.inventory[item["Name"]]["stock"].pop(0)
            #         item["Quantity"] = item["Quantity"] - stock_res["Recent Quantity"]
            #         # 1. Pop the record from the stock database
            #         # 2. Add entry to the stock consumed array
            #         # 3. Subtract recent quantity from item quantity
            #         pass
            #     else:
            #         stock_consumed.append(
            #             {
            #                 "Name": item["Name"],
            #                 "Quantity": item["Quantity"],
            #                 "Cost": stock_res["Recent CPU"]
            #             }
            #         )
            #
            #         self.inventory[item["Name"]]["stock"][0]["quantity"] = self.inventory[item["Name"]]["stock"][0][
            #                                                                    "quantity"] - item["Quantity"]
            #         item["Quantity"] = 0
            #         # 2. Add entry to the stock consumed array
            #         # 3. Subtract recent quantity from item quantity
            #         pass
    def sell_item(self,item_name,quantity,cost_per_unit):
        self.remove_item(item_name,quantity)
        self.running_balance += quantity*cost_per_unit
        estimated_value = self.estimate_cost(item_name,quantity)["est_val"]
        self.transaction_log += [{"Item_Name": item_name,"Estimated_Value": estimated_value,"Sale_value":quantity*cost_per_unit,"Overall_profit":(quantity*cost_per_unit)-estimated_value}]
    def purchase(self,item_name,quantity,cost_per_unit):
        # do something here later that relates to actual purchases
        self.running_balance -= quantity*cost_per_unit
        self.get_item(item_name,quantity,cost_per_unit)

    def bulk_purchase(self,orderlist=[]):
        for order in orderlist:
            if isinstance(order, dict):
                self.purchase(order["name"],order["quantity"],order["cost_per_unit"])
            else:
                self.purchase(order[0], order[1], order[2])

    def mine_item(self,item_name,quantity,cost_per_unit):
        self.get_item(item_name, quantity, cost_per_unit)

    def bulk_mine(self,orderlist=[]):
        for order in orderlist:
            if isinstance(order, dict):
                self.purchase(order["name"],order["quantity"],order["cost_per_unit"])
            else:
                self.purchase(order[0], order[1], order[2])

    def predict_build_cost(self,item_name,quantity):
        self.take_snapshot()
        # self.print_report(whitelist_items=["TPC1","TPC2","TIP"])
        results = self.produce(item_name,quantity,send_prints=False)
        # self.print_report(whitelist_items=["TPC1","TPC2","TIP"])
        self.load_snapshot()
        # self.print_report(whitelist_items=["TPC1","TPC2","TIP"])
        return results

    def estimate_cost(self,item_name,quantity):
        if item_name not in list(self.inventory.keys()):
            self.initialise_item(item_name)
        stock_res = self.get_item_stock(item_name=item_name)
        enough_stock = stock_res["Total Quantity"] > quantity
        remaining_stock = stock_res["Total Quantity"] - quantity
        estimated_value = 0
        avg_ppu = 0 if stock_res["Total Quantity"] == 0 else stock_res["Total Value"] / stock_res["Total Quantity"]
        # if enough_stock:

        for stock in self.inventory[item_name]["stock"]:
            stock_quantity = stock["quantity"]
            if stock_quantity >= quantity:
                estimated_value += quantity*stock["cost_per_unit"]
                quantity = 0
            else:
                estimated_value += stock_quantity*stock["cost_per_unit"]
                quantity -= stock_quantity
        # Estimated value of only the stock in system, so no averages are included for missing stock
        estimated_value_only_instock = estimated_value
        if quantity > 0:
            estimated_value += (quantity*avg_ppu)


                #print(stock) # returns {'quantity': 95989, 'cost_per_unit': 6976.31700311693}
        # else:
        #     inventory_difference = quantity-stock_res["Recent Quantity"]
        #     est_value_of_difference = avg_ppu * inventory_difference
        #     estimated_value = est_value_of_difference + stock_res["Total Value"]

        return {"est_val":estimated_value,"remaining_stock":remaining_stock,"est_val_authentic":estimated_value_only_instock}

    def blueprint_exists(self,item):
        found = False
        for BP_type in recipies:
            if item in recipies[BP_type]:
                found = True
        return found

    # def bulk_build_calculation(self,build_reqs=[]):
    #     self.take_snapshot()
    #     # Calculates cost of a build job based on inventory first, then tries to build the components
    #     #build requirements should look like:
    #     # [
    #     #     {"Name":name,"Quantity":qty}
    #     # ]
    #     valuation = 0
    #     stock_to_purchase = []
    #     build_order = []
    #     dont_quit_loop = len(build_reqs) > 0
    #     while dont_quit_loop:
    #         input("continue>>")
    #         print(f" build requs={build_reqs}")
    #
    #         dont_quit_loop = len(build_reqs) > 0
    #         new_build_reqs = []
    #         for item in build_reqs:
    #             print("-Item Data-")
    #             print(item)
    #             print(item["Name"])
    #             est_cost_info = self.estimate_cost(item["Name"],item["Quantity"])
    #             print(est_cost_info)
    #             valuation += est_cost_info["est_val_authentic"]
    #             if est_cost_info["remaining_stock"] < 0:
    #                 required_extras = est_cost_info["remaining_stock"]*-1
    #                 print(f"Required extra stock: {required_extras}")
    #                 if self.blueprint_exists(item['Name']):
    #                     new_build_reqs += [{"Name":item["Name"],"Quantity":required_extras}]
    #                     build_order += [{"Name":item["Name"],"Quantity":required_extras}]
    #                     self.produce(item["Name"],required_extras)
    #                 else:
    #                     stock_to_purchase += [{"Name":item,"Quantity":required_extras}]
    #         build_reqs = new_build_reqs
    #         print(f"new build requs={new_build_reqs}")
    #     self.load_snapshot()
    #     return {"valuation":valuation,"stock_to_purchase":stock_to_purchase,"build_order":build_order}

    def produce(self,item_name,quantity,consumes=[],is_reaction = True, send_prints=True):
        self.initialise_item(item_name)
        stock_consumed = []
        missing_stock = []
        if consumes == []:
            category = "Reactions" if is_reaction else "Blueprints"
            category = "Blueprints" if item_name in list(recipies["Blueprints"].keys()) else "Reactions"
            consumes = recipies[category][item_name]()().return_reqs_items(quantity)
        consumes_checklist = consumes
        hasitems = True
        for item in consumes_checklist:
            # print(self.inventory.keys())
            if item['Name'] not in list(self.inventory.keys()):
                # hasitems = False
                # print(f"Out of stock of {item['Name']} - Needs {item["Quantity"]} to produce {item_name}")
                self.initialise_item(item['Name'])

            stock_res = self.get_item_stock(item["Name"])

            if stock_res["Total Quantity"] < item['Quantity']:
                maximum_production = (quantity/item['Quantity'])*stock_res["Total Quantity"]
                hasitems = False
                missing_stock += [{"item_name":item['Name'],"Quantity":item["Quantity"]}]
                if send_prints:
                    print(f"-- Error ({item['Name']}) --")
                    print(f"Out of stock of {item['Name']} - Needs {item["Quantity"]} to produce {item_name}")
                    print(f"The most amount of {item_name} that can be produced is {maximum_production}")
                    print("----")


        if hasitems:
            if send_prints:
                print(f"Produced {quantity}x {item_name}")
            for item in consumes_checklist:
                while item["Quantity"] > 0:
                    stock_res = self.get_item_stock(item["Name"])
                    if stock_res["Recent Quantity"] <= item["Quantity"]:
                        stock_consumed.append(
                            {
                                "Name":item["Name"],
                                "Quantity":stock_res["Recent Quantity"],
                                "Cost":stock_res["Recent CPU"]
                            }
                        )
                        if send_prints:
                            print(f"    consumed {stock_res["Recent Quantity"]}x {item['Name']}")
                        self.inventory[item["Name"]]["stock"].pop(0)
                        item["Quantity"] = item["Quantity"] - stock_res["Recent Quantity"]

                    else:
                        stock_consumed.append(
                            {
                                "Name": item["Name"],
                                "Quantity": item["Quantity"],
                                "Cost": stock_res["Recent CPU"]
                            }
                        )
                        if send_prints:
                            print(f"    consumed {item["Quantity"]}x {item['Name']}")
                        self.inventory[item["Name"]]["stock"][0]["quantity"] = self.inventory[item["Name"]]["stock"][0]["quantity"] - item["Quantity"]
                        item["Quantity"] = 0
                        # 2. Add entry to the stock consumed array
                        # 3. Subtract recent quantity from item quantity

            total_value = 0
            for stock in stock_consumed:
                total_value += stock["Quantity"]*stock["Cost"]



            self.get_item(item_name,quantity,total_value/quantity)
            return {"success":True,"total_value":total_value,"qty_produced":quantity,"unit_value":total_value/quantity}
        return {"success":False,"missing_stock":missing_stock}
    def print_report(self,whitelist_items = []):
        for item in whitelist_items:
            self.initialise_item(item)
        print("#  STOCK REPORT")
        running_value = 0
        for item in self.inventory:
            if item in whitelist_items or whitelist_items == []:
                stock_res = self.get_item_stock(item)
                print(f"   {item}")
                print(f"     Value:    {stock_res['Total Value']}")
                print(f"     Quantity: {stock_res['Total Quantity']}")
                print(f"     Uniq Qty. {stock_res['Unique Prices']}")
                running_value += stock_res["Total Value"]

        print("# Totals")
        print(f"  Running Balance:  {self.running_balance}")
        print(f"  Stock Value:      {running_value}")
    def print_price_report(self,item):
        if item not in self.inventory:
            self.initialise_item(item)
        print(f"# STOCK REPORT FOR: {item}")
        for stock in self.inventory[item]["stock"]:
            print(f"    {stock["quantity"]} @ {stock["cost_per_unit"]}")
        print("    ---_-----")
        stock_res=self.get_item_stock(item)
        print(f"    {stock_res["Total Quantity"]} @ {stock_res["Total Value"]}")

    def get_stock_report(self,whitelist_items = []):
        for item in whitelist_items:
            self.initialise_item(item)
        print(f"# ITEM STOCKS")
        for item in self.inventory:
            if item in whitelist_items or whitelist_items == []:
                for stock in self.inventory[item]["stock"]:
                    print(f"{item} {stock['quantity']}")





