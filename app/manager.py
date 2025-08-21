from processor import processor
from fetcher import DataLoader
import json

class manager:
    def __init__(self):
        self.proce=processor()
        self.data=self.proce.funk()
    def data_of_json(self):
        self.list_of_json=[]
        for i in range(len(self.data)):
            self.db = self.data.iloc[i, :].to_dict()
            self.list_of_json.append(self.db)
        return self.list_of_json
# a=manager()
# print (a.data_of_json())
