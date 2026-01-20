def user_album(artist_name, artist_album):
    """To diaplay user's artist name and album"""
    artist = {'name': a_name, 'album': a_album }
    print("This popular muaician " + a_name + ", sang the song '" + a_album + "'.")    
    return artist
    
while True:
    #To accept name and album title
    print("\nWe need your artist name and artist album.")
    print("(Press or Enter 'q' to quit)")
    
    a_name = input("Enter your artist name: ")
    if a_name == 'q':
        break;
        
    a_album = input("Enter your artist album: ")
    if a_album == 'q':
        break;
        
    A = user_album(a_name, a_album)
    print(A)