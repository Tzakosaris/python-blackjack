
import random
#Ranking system
rank={"ace" : 11,
    "two" : 2,
    "three" : 3,
    "four" : 4,
    "five" : 5,
    "six" : 6,
    "seven" : 7,
    "eight" : 8,
    "nine" : 9,
    "ten" : 10,
    "jack" : 10,
    "king" : 10,
    "queen" : 10}
#card values, suits and ranks
class Card :
    def __init__(self,rank,suit):
        self.rank=rank
        self.suit=suit
    def __str__(self):
        return str(self.rank)+" of "+str(self.suit)
#deck and shuffling
class Deck:
    def __init__(self):
        self.cards=[]
        for suit in ["♠","♥","♦","♣"]:
            for r in rank:
                c= Card (r,suit)
                self.cards.append(c)
        self.shuffle()
    def __str__(self):
        return ", ".join([str(card)for card in self.cards])
    def shuffle (self):
        random.shuffle(self.cards)
#players hand
class Hand :
    def __init__(self,deck):
        self.hands=[]
        for bnvgf in range (2):
            hg=deck.cards.pop()
            self.hands.append(hg)
    def score(self):
        psum=0
        for k in self.hands:
            psum+=rank[k.rank]
        return psum
    def __str__(self):
        return "Your hand is "+", ".join([str(card)for card in self.hands])+" and the sum of your cards is:"+str(self.score())
#dealers hand
class Houses :
    def __init__(self,deck):
        self.house=[]
        for bnvgf in range (2):
            gh=deck.cards.pop()
            self.house.append(gh)
    def dscore(self):
        dsum=0
        for l in self.house:
            dsum+=rank[l.rank]
        return dsum
    def __str__(self):
        return "The dealers hand is"+", "+ str(self.house[0])+" and ??? of ???"
#game rules
def game():
    d=Deck()
    phand=Hand(d)
    dhouse=Houses(d)
    print(phand)
    print(dhouse)
    win=True
    score=phand.score()
    while score<21 and win==True :
        des=input("do you want to hit or stand?")
        if des=="hit":
            ok=d.cards.pop()
            phand.hands.append(ok)
            print(phand)
        elif score>21 :
            for cards in phand.hands:
                if rank=="ace":
                    score-=10
                else:
                    win=False
                    print("You bust!💥")
        elif des=="stand":
            break
        score=phand.score()
    if score>21 :
        for cards in phand.hands :
            if cards.rank=="ace":
                score-=10
        else:
            win=False
            return("You bust!💥")
    else:
        dscore=dhouse.dscore()
        while dscore<17 and win==True  :
            gh=d.cards.pop()
            dhouse.house.append(gh)
            print("dealers hand was",*dhouse.house,"and the sum was",dscore)
            dscore=dhouse.dscore()
        if dscore>21 and win==True:
            if dscore>21 :
                for cards in dhouse.house :
                    if cards.rank=="ace":
                        dscore-=10
                    else:
                        win=True
                        print("dealers hand was",*dhouse.house,"and the sum was",dscore)
                        return "dealer bust, you win!🥳"
        elif score<=dscore :
            win=False
            print("dealers hand was",*dhouse.house,"and the sum was",dscore)
            return "dealer wins💥"
        elif dscore<score:
            print("dealers hand was",*dhouse.house,"and the sum was",dscore)
            return "you win🥳"
answer=input("do you want to play a round of white joker? (yes or no):")
while answer=="yes":
    print(game())
    answer=input("do you want to play a round of white joker? (yes or no):")
