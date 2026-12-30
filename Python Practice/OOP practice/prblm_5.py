#Write a class "train" which has meathods to book a ticket, get status(no.seats) and get fare information of train running under indian railways 

from random import randint

class train:
    def __init__(self,trainNo):
        self.trainNo = trainNo

    def book(self,fro,to):
        print(f"Your Ticket is booked from {fro} to {to} in train {self.trainNo}")

    def getstatus(self):
        print(f"train of train number {self.trainNo} is running on time")

    def getfare(self,fro,to):
        print(f"The Fare of Ride {self.trainNo} From {fro} to {to} is {randint(200,700)}")

t = train(53407)
t.book("Delhi","Dehradun")
t.getstatus()
t.getfare("delhi","dehradun")

     