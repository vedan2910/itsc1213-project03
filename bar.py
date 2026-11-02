class Bar:
    def __init__(self,name,value,category):
        if name is None:
            raise ValueError('Name cannot be None')
        if value is None:
            raise ValueError('Value cannot be None')
        if category is None:
            raise ValueError('Category cannot be None')
        self.name = name
        self.value = value
        self.category = category

    def get_name(self):
        return self.name

    def get_value(self):
        return self.value

    def get_category(self):
        return self.category
    def __lt__(self,other):
        return self.value<other.value
if __name__ == "__main__":
    first = Bar("Apex Arena", 1200, "Action")
    second = Bar("Space Builders", 1500, "Sandbox")

    bars = [first, second]
    bars.sort(reverse=True) # calls __lt__ to sort
    for bar in bars:
        print(bar.get_name(), bar.get_value())
