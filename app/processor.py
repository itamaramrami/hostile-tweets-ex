import pandas as pd 
from fetcher import DataLoader
from nltk.sentiment.vader import SentimentIntensityAnalyzer


class processor:
    def __init__(self):
        
        self.df=DataLoader()
        self.db=pd.DataFrame(self.df.get_data())
    
    def red_txt(self):
        with open(r"C:\Users\IMOE001\Desktop\hostile-tweets-ex\data\weapons.txt", 'r') as file:
            self.weapons = [w.strip() for w in file.read().split(",")]
        return self.weapons
    
    def list_of_text(self,text):
        self.data = text.lower().split()
        return self.data

    def The_rare_word(self, text):
        full_data = self.list_of_text(text)
        word_counter = pd.Series(full_data).value_counts()
        return  word_counter.head(1).index.to_list()               
    
    
    def Adding_the_word_rarest(self):
        self.db["rarest_word"]=self.db["Text"].apply(lambda x: self.The_rare_word(x))
        return self.db


    def Emotion_test(self,text):
        self.score=SentimentIntensityAnalyzer().polarity_scores(text)
        if self.score["compound"]>0.5 and self.score["compound"]<1:
            return "Positive text"
        if self.score["compound"]>0.5 and self.score["compound"]<1:
            return "Neutral  text"
        if self.score["compound"]>-1 and self.score["compound"]<-0.5:
            return "Negative  text"
        else:
            return "no emotion"
    def Adding_the_word_sentiment(self):
        self.db["sentiment"]=self.db["Text"].apply(lambda x: self.Emotion_test(x))
        return self.db

    def Weapon_inspection(self,text):
        self.weapon=self.red_txt()
        self.text=self.list_of_text(text)
        for i in self.text:
            if i in self.weapon:
                return i
            else:
                return " "

    def Adding_the_word_weapons(self):
        self.db["weapons_detected"]=self.db["Text"].apply(lambda x: self.Weapon_inspection(x))
        return self.db

    def funk(self):
        self.data=self.Adding_the_word_rarest()
        self.data=self.Adding_the_word_sentiment()
        self.data=self.Adding_the_word_weapons()
        return self.data
        

    