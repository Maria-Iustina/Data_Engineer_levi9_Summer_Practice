playlist = []       # lista goala

playlist.append("Blinding Lights")
playlist.append("Levitating")
playlist.append("Stay")

print("După adăugare:", playlist)

#  Inserează o melodie pe poziția 2 (indexul 1)
playlist.insert(1, "Peaches")

print("După inserare:", playlist)

# Mută ultima melodie în față
last_song = playlist.pop()      # scoate ultima melodie
playlist.insert(0, last_song)   # o pune la început

print("După mutare:", playlist)

# Șterge o melodie după nume
song_to_remove = "Stay"

if song_to_remove in playlist:
    playlist.remove(song_to_remove)
else:
    print(f"'{song_to_remove}' nu este în playlist.")

print("După ștergere:", playlist)

# Afișează playlist-ul numerotat
for i, song in enumerate(playlist, start=1):
    print(f"{i}. {song}")