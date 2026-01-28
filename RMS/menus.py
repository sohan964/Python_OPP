class Menu:
    def __init__(self):
        self.items = [] #items er tables
    
    def add_menu_item(self, item):
        self.items.append(item)
    
    #find item by name
    def find_item(self, item_name):
        for item in self.items:
            if item.name.lower() == item_name.lower():
                return item
        return None
    
    #delete item by name
    def remove_item(self, item_name):
        item = self.find_item(item_name)
        if item:
            self.items.remove(item)
            print("item delete success")
        else:
            print("item not found")
        
    def show_menu(self):
        print("***Menus***")
        print("Name\tPrice\tQuantity")
        for item in self.items:
            print(f"{item.name}\t{item.price}\t{item.quantity}")
