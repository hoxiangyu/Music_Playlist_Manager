
# ==========================================
# CSC1024 - PROGRAMMING PRINCIPLES
# MUSIC PLAYLIST MANAGER
# ==========================================

SONGS_FILE = "songs.txt"
PLAYLISTS_FILE = "playlists.txt"
LISTENING_FILE = "listening.txt"


# ==========================================
# FILE HANDLING FUNCTIONS
# ==========================================

def load_file(filename):
    records = []

    try:
        with open(filename, "r") as file:
            for line in file:
                line = line.strip()

                if line:
                    records.append(line.split("|"))

    except FileNotFoundError:
        print("File not found:", filename)

    return records


def save_file(filename, records):
    with open(filename, "w") as file:
        for record in records:
            file.write("|".join(map(str, record)) + "\n")


def load_songs():
    return load_file(SONGS_FILE)


def load_playlists():
    return load_file(PLAYLISTS_FILE)


def load_listening():
    return load_file(LISTENING_FILE)


# ==========================================
# VALIDATION FUNCTIONS
# ==========================================

def find_song(song_id, songs):
    for song in songs:
        if song[0] == song_id:
            return song

    return None


def find_playlist(playlist_id, playlists):
    for playlist in playlists:
        if playlist[0] == playlist_id:
            return playlist

    return None


def get_non_empty(prompt):
    while True:
        value = input(prompt).strip()

        if value:
            return value

        print("Input cannot be empty.")
def pause_screen():
    input("\nPress Enter to return to the main menu...")


# ==========================================
# ADD SONG
# ==========================================

def add_song():
    songs = load_songs()
    playlists = load_playlists()
    listening = load_listening()

    print("\n--- ADD SONG ---")

    song_id = get_non_empty("Enter Song ID: ")

    if find_song(song_id, songs):
        print("Error: Song ID already exists.")
        return

    title = get_non_empty("Enter song title: ")
    artist = get_non_empty("Enter artist: ")
    genre = get_non_empty("Enter genre: ")

    playlist_id = get_non_empty("Enter Playlist ID: ")

    if not find_playlist(playlist_id, playlists):
        print("Error: Playlist does not exist.")
        return

    songs.append([song_id, title, artist, genre, playlist_id])
    listening.append([song_id, "0", "0"])

    save_file(SONGS_FILE, songs)
    save_file(LISTENING_FILE, listening)

    print(f"Song {song_id} added successfully!")
    print("Initial play count: 0")
    print("Initial rating:0")


# ==========================================
# UPDATE SONG
# ==========================================

def update_song():
    songs = load_songs()
    playlists = load_playlists()

    print("\n--- UPDATE SONG ---")

    song_id = input("Enter Song ID to update: ").strip().upper()
    song = find_song(song_id, songs)

    if not song:
        print("Song not found.")
        return

    print("Leave a field blank to keep its current value.")
    print(f"Song ID to update: {song_id}")
    print("Current title:", song[1])
    title = input("New title: ").strip()
    artist = input("New artist: ").strip()
    genre = input("New genre: ").strip()
    playlist_id = input("New Playlist ID: ").strip()

    if title:
        song[1] = title

    if artist:
        song[2] = artist

    if genre:
        song[3] = genre

    if playlist_id:
        if not find_playlist(playlist_id, playlists):
            print("Playlist does not exist.")
            return

        song[4] = playlist_id

    save_file(SONGS_FILE, songs)

    print("Song updated successfully!")


# ==========================================
# DELETE SONG
# ==========================================

def delete_song():
    songs = load_songs()
    listening = load_listening()

    print("\n--- DELETE SONG ---")

    song_id = input("Enter Song ID to delete: ").strip()

    song = find_song(song_id, songs)

    if not song:
        print("Song not found.")
        return
    print(f"Found: {song[1]}-{song[2]}")
    confirmation = input(
        "Are you sure you want to delete this song? (Y/N): "
    ).strip().upper()

    if confirmation == "y".upper():
        songs = [s for s in songs if s[0] != song_id]
        listening = [l for l in listening if l[0] != song_id]
        print("Song deleted successfully!")
        print("Related listening record removed.")
        save_file(SONGS_FILE, songs)
        save_file(LISTENING_FILE, listening)

        print("Song deleted successfully!")

    else:
        print("Deletion cancelled.")


# ==========================================
# LOG LISTENING ACTIVITY
# ==========================================

def log_listening():
    songs = load_songs()
    listening = load_listening()

    print("\n--- LOG LISTENING ACTIVITY ---")

    song_id = input("Enter Song ID: ").strip()

    if not find_song(song_id, songs):
        print("Song not found.")
        return

    record = None

    for item in listening:
        if item[0] == song_id:
            record = item
            break

    if record is None:
        record = [song_id, "0", "0"]
        listening.append(record)

    try:
        print(f"Current playcount: {record[1]}")
        plays = int(input("Enter number of additional plays: "))

        if plays <= 0:
            print("Number of plays must be positive.")
            return

        rating = int(input("Enter rating (1-5): "))

        if rating < 1 or rating > 5:
            print("Rating must be between 1 and 5.")
            return

    except ValueError:
        print("Please enter valid whole numbers.")
        return

    record[1] = str(int(record[1]) + plays)
    record[2] = str(rating)

    save_file(LISTENING_FILE, listening)

    print("Listening activity saved!")
    print(f"Updated playcount: {record[1]}")
    print(f"Updated rating: {record[2]}")


# ==========================================
# DISPLAY PLAYLIST
# ==========================================

def display_playlist():
    songs = load_songs()
    playlists = load_playlists()
    listening = load_listening()

    print("\n--- DISPLAY PLAYLIST ---")

    playlist_id = input("Enter Playlist ID: ").strip()
    playlist = find_playlist(playlist_id, playlists)

    if not playlist:
        print("Playlist not found.")
        return

    print("\nPlaylist:", playlist[1])
    print("Mood:", playlist[2])

    playlist_songs = [
        song for song in songs if song[4] == playlist_id
    ]

    playlist_songs.sort(key=lambda song: song[1].lower())

    if not playlist_songs:
        print("This playlist has no songs.")
        return

    print(f"{'ID':<8}{'TITLE':<20}{'ARTIST':<18}"
          f"{'GENRE':<12}{'PLAYS':<10}{'RATING':<10}")
    

    for song in playlist_songs:
        record = next(
            (item for item in listening if item[0] == song[0]),
            None
        )

        if record:
            plays = record[1]
            rating = record[2]
        else:
            plays = "0"
            rating = "0"

        print(
            f"{song[0]:<8}{song[1]:<20}{song[2]:<18}"
            f"{song[3]:<12}{plays:<10}{rating:<10}"
        )

   


# ==========================================
# GENERATE SUMMARY
# ==========================================

def generate_summary():
    songs = load_songs()
    playlists = load_playlists()
    listening = load_listening()

    print("\n--- MUSIC SUMMARY ---")

    # Number of songs in each playlist
    print("\nSongs per playlist:")

    for playlist in playlists:
        count = sum(
            1 for song in songs if song[4] == playlist[0]
        )

        print(playlist[1], ":", count, "songs")

    # Calculate total plays
    play_counts = {}

    for record in listening:
        try:
            play_counts[record[0]] = int(record[1])
        except ValueError:
            play_counts[record[0]] = 0

    if not songs:
        print("\nNo songs available.")
        return

    # Most played song
    most_played = max(
        songs,
        key=lambda song: play_counts.get(song[0], 0)
    )

    print("\nMost played song:", most_played[1])
    print("Total plays:", play_counts.get(most_played[0], 0))

    # Total plays by genre
    genre_plays = {}

    for song in songs:
        genre = song[3]
        plays = play_counts.get(song[0], 0)

        genre_plays[genre] = genre_plays.get(genre, 0) + plays

    if genre_plays:
        top_genre = max(genre_plays, key=genre_plays.get)

        print("\nGenre with most plays:", top_genre)
        print("Total plays:", genre_plays[top_genre])


# ==========================================
# EXPORT SUMMARY
# ==========================================

def export_summary():
    songs = load_songs()
    playlists = load_playlists()
    listening = load_listening()

    lines = []
    lines.append("MUSIC PLAYLIST MANAGER SUMMARY")
    lines.append("=" * 40)

    lines.append("\nSONGS PER PLAYLIST")

    for playlist in playlists:
        count = sum(
            1 for song in songs if song[4] == playlist[0]
        )

        lines.append(f"{playlist[1]}: {count} songs")

    play_counts = {}

    for record in listening:
        try:
            play_counts[record[0]] = int(record[1])
        except ValueError:
            play_counts[record[0]] = 0

    lines.append("\nMOST PLAYED SONG")

    if songs:
        most_played = max(
            songs,
            key=lambda song: play_counts.get(song[0], 0)
        )

        lines.append(
            f"{most_played[1]} - "
            f"{play_counts.get(most_played[0], 0)} plays"
        )
    else:
        lines.append("No songs available.")

    genre_plays = {}

    for song in songs:
        genre = song[3]
        genre_plays[genre] = (
            genre_plays.get(genre, 0)
            + play_counts.get(song[0], 0)
        )

    lines.append("\nGENRE WITH MOST PLAYS")

    if genre_plays:
        top_genre = max(genre_plays, key=genre_plays.get)
        lines.append(
            f"{top_genre}: {genre_plays[top_genre]} plays"
        )
    else:
        lines.append("No genre data available.")

    with open("summary.txt", "w") as file:
        file.write("\n".join(lines))

    print("Summary exported to summary.txt successfully!")


# ==========================================
# MAIN MENU
# ==========================================

def main():

    while True:

        print("\n====================================")
        print("       MUSIC PLAYLIST MANAGER       ")
        print("====================================")

        print("1. Add Song")
        print("2. Update Song")
        print("3. Delete Song")
        print("4. Log Listening Activity")
        print("5. Display Playlist")
        print("6. Generate Summary")
        print("7. Export Summary")
        print("8. Exit")

        choice = input("\nEnter your choice (1-8): ").strip()

        if choice == "1":
            add_song()

        elif choice == "2":
            update_song()

        elif choice == "3":
            delete_song()

        elif choice == "4":
            log_listening()

        elif choice == "5":
            display_playlist()

        elif choice == "6":
            generate_summary()

        elif choice == "7":
            export_summary()

        elif choice == "8":
            print("Thank you for using Music Playlist Manager!")
            break

        else:
            print("Invalid choice. Please enter 1-8.")
        pause_screen()

# Start the program
if __name__ == "__main__":
    main()
