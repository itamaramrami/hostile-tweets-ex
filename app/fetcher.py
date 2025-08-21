from pymongo import MongoClient ,errors

class DataLoader:
    def __init__(self):
        self.uri="mongodb+srv://IRGC:iraniraniran@iranmaldb.gurutam.mongodb.net/"
        self.client = MongoClient(self.uri)
        self.db=self.client.IranMalDB
        
    def getcool(self):
        return self.db.list_collection_names()
        
    def get_data(self):
        col1=self.getcool()
        col = self.db[col1[0]]
        return list(col.find())  


# a=DataLoader()
# print(a.get_data())