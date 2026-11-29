import os

Auction = True

auction_members = {}


def add(name,bid_amt):
    auction_members[name] = bid_amt


while Auction:
   # new_auction_members.clear()
    print("Welcome to bidding auction")
    name = input("Enter the name of the bidder\n")
    bid_amt = int(input("Enter the bidding amount\n"))
    
    add(name,bid_amt)
    
    max = 0
    #winner = ""
    for name,bid in auction_members.items():
        if bid>=max:
            max = bid 
            winner = name 
    
    continuation = input("Do You want to continue ? \n Type Yes or No\n").lower()         

    if continuation == "yes" :
        Auction = True
        os.system("cls" if os.name == "nt" else "clear")
    else:
        Auction = False
        print(f"The winner in the auction is {winner}")
   

