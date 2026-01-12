import requests
import time
import sys
import unicodedata

def remove_accents(input):
    return "".join(c for c in unicodedata.normalize('NFD', input)
          if unicodedata.category(c) != 'Mn')

def typing_efect(text, delay):
    for char in text:
        sys.stdout.write(char)
        sys.stdout.flush()
        time.sleep(delay)
    print("\n")


def find_lyrics(artist, title):

    clean_artist = remove_accents(artist)
    clean_title = remove_accents(title)

    url = f"https://api.lyrics.ovh/v1/{clean_artist}/{clean_title}"

    try:

        response = requests.get(url)
        response.raise_for_status()

        if response.status_code == 200:
            dados = response.json()
            return dados.get('lyrics', 'Lyrics not found.')
        
        else:
            return "Error: Song or artist not found."
        
    except Exception as e:
        return f"Connection failed: {e}"
    
artist = input("Type artist name:").strip()
title = input("Type song title:").strip()

lyrics = find_lyrics(artist, title)

print(f"Lyrics for '{title}' by '{artist}':\n")

if lyrics:
    print("-" * 30)

    typing_efect(lyrics, 0.15)
    print("-" * 30)

else:
    print("Lyrics not found. Verify song title or artist name!")


