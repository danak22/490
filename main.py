import requests


API_URL = "https://student-info-api.netlify.app/.netlify/functions/submit_student_info"


payload = {
    "UCID": "dn48",   
    "first_name": "Dev",
    "last_name": "Nakrani",
    "github_username": "danak22",
    "discord_username": "dev2224",
    "favorite_cartoon": "Ben 10",
    "favorite_language": "Python",
    "movie_or_game_or_book": "Interstellar",
    "section": "103"
}

try:
    r = requests.post(API_URL, json=payload)

    print("HTTP Status Code:", r.status_code)
    print("Server Response:", r.text)

    if r.ok:
        print("✓ Record submitted successfully.")
    else:
        print("✗ Failed to submit. Double-check your fields.")

except requests.exceptions.RequestException as err:
    print("Request error:", err)
