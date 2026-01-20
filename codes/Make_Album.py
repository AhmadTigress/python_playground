def make_album(artist_name, album_title):
    """A function describing a music album"""
    music_album = {'name': artist_name, 'title': album_title}
    #This print all the whole function calls
    print(music_album)    
    return music_album

#creating three dictionaries
album1 = make_album('Micheal Jackson', 'You are not alone')
album2 = make_album('jordin spark', 'No air')
album3 = make_album('tupac shakur', 'All eyez in me')
#This print a single function call
print(album2)

while True:
    #Get input from users
    a_name = input("Enter your artist name" )
    a_title() = input("Enter your artist album: ")
    
    
    make_album(a_name, a_title)