def find_winner(bidder_details):
    highest_bid = 0
    winner = ''
    for bidder, bidding_price in bidder_details.items():
        if bidding_price > highest_bid:
            highest_bid = bidding_price
            winner = bidder
    print(f"The winner is {winner} with a bid of ${highest_bid}.")

# Initialize an empty dictionary to store bidder data
bidder_data = {}

# This variable controls the loop
end_of_bidding = False

while not end_of_bidding:
    # Get name and price from bidders
    name = input("What is your name? ").title()
    price = int(input("What is your bid price? "))
    
    # Add key-value pair to the dictionary
    bidder_data[name] = price
    
    # Ask if there are more bidders
    more_bidders = input("Are there more bidders? Type 'yes' or 'no': ").lower()
    
    if more_bidders == 'no':
        end_of_bidding = True  # Correctly update the loop control variable
        find_winner(bidder_data)  # Call the function to determine the winner
    elif more_bidders == 'yes':
        continue  # Continue the loop to ask for more bids
    else:
        print("Please type 'yes' or 'no'.")
