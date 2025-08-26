stuff = {'rope': 1, 'torch': 6, 'gold coin': 42, 'dagger': 1, 'arrow': 12}

dragonLoot = ['gold coin', 'dagger', 'gold coin', 'gold coin', 'ruby']

def addToInventory(inventory, addedItems):
    for i in addedItems:
        inventory.setdefault(i,0)
        inventory[i] += 1
    return inventory

def displayInventory(inventory):

    print('Inventory:')

    numberOfItems = 0
    for k in inventory:
        print(str(inventory[k]) + ' ' + k)
        numberOfItems = numberOfItems + inventory[k]

    print('Total number of items: ' + str(numberOfItems))    

stuff = addToInventory(stuff, dragonLoot)

displayInventory(stuff)
