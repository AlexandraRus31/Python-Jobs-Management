class Repository: #clasa Repository are functionalitati generale add, delete, update, get all

    def __init__(self): #constructorul functiei
        self._entitiesList = [] #lista de entitati

    def find_position(self, entity): #functie care returneaza pozitia unei entitati sau -1 in caz contrar
        for i in range(len(self._entitiesList)):
            if self._entitiesList[i] == entity:
                return i
        return -1

    def add(self, entity): #functie de adaugare cu verificare
        if self.find_position(entity) != -1:
            raise Exception("Already exists!")
        self._entitiesList.append(entity)

    def delete(self, entity): #functie de stergere cu verificare
        position = self.find_position(entity)
        if position == -1:
            raise Exception("Does not exist!")
        del self._entitiesList[position]

    def update(self, entity): #functie de update cu verificare
        position = self.find_position(entity)
        if position == -1:
            raise Exception("Does not exist!")
        self._entitiesList[position] = entity

    def get_all(self): #functie care returneaza lista cu entitati
        return self._entitiesList
