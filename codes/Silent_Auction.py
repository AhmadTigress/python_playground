def find_winner(bid
der_details):  #{"jenny":482" "Ismail":938, "Rashjan":837}
    """To choose a bidder with the highest bidding price"""
    highest_bid = 0
    winner = ''
    for bidder, bidding_price in bidder_details.items():
        if bidding_price > highest_bid:
            highest_bid = bidding_price
            winner = bidder
            #print(highest_bid)  
    #The print statement is placed outside the for loop so that
    #...the result is displayed only once after the complete iteration
    #...ie checking each key-value pair
    print(f"{winner} has the highest bid of {highest_bid}")        
        

bidder_data = {}
end_of_bidding = False
while not end_of_bidding:
    #Get name and price from bidders
    name = input("What is your name?").title()
    price = int(input("What is your bid price? "))
    #Key-value pair in the dictionary
    bidder_data[name] = price
    
    #Ask if there are more bidder
    more_bidders = input("Are there more bidders? Type 'yes' or 'no'...").lower()
    if more_bidders == 'no':
        end_of_biding = True
        find_winner(bidder_data)
        break;
    elif more_bidders == 'yes':
        continue;  #Loop will continue to ask for more bidders
    else:
        print("Please, enter 'yes' or 'no'!")
    