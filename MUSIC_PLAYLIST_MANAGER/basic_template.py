SONGS_FILE="songs.txt"
PLAYLISTS_FILE="playlists.txt"
LISTENING_FILE="listening.txt"
#=====FILE HANDLING====
def load_file(filename):
    records=[]

    try:
        with open(filename,"r")as file:
            for line in file:
                line=line.strip()
                if line:
                    records.append(line.split("|"))
    except FileNotFoundError:
        print(f"File not found:", filename)
    return records
def save_file(filename,records):
    with open(filename,"w") as file:
        for record in records:
            file.write("|".join(map(str,record))+"\n")
def load_songs():
    return load_file(SONGS_FILE)
def load_playlists():
    return load_file(PLAYLISTS_FILE)
def load_listening():
    return load_file(LISTENING_FILE)

#====VALIDATION FUNCTIONS====
def find_song(song_id,songs):
    for song in songs:
        if song[0]==song_id:
            return song
    return None
def find_playlist(playlist_id,playlists):
    for playlist in playlists:
        if playlist[0]==playlist_id:
            return playlist
    return None
def get_non_empty(prompt):
    while True:
        value=input(prompt).strip()
        if value:
            return value
        print("Error.Input cannot be empty.")
def pause_screen():
    input("\nPress Enter to return to the main menu...")

#====MAIN MENU====
def main():
    while True:
        print("====MUSIC PLAYLIST MANAGER====")

        print("1.Add new Song")
        print("2.Update song details")
        print("3.Delete a song")
        print("4.Log listening activity")
        print("5.Display playlist")
        print("6.Generate listening summary")
        print("7.Export summary to file")
        print("8.Exit")


        choice=input("\nEnter your choice(1-8):").strip()
        
if __name__=="__main__":
    main()




    

