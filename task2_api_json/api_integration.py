"""
Task 2: API Integration & JSON Handling
Alfido Tech - Python Developer Internship

What this script does:
1. Fetches live data from a free public API (JSONPlaceholder - no key needed,
   very stable, made specifically for testing/learning API calls)
2. Parses the JSON response into normal Python dicts/lists
3. Applies filtering/search logic (search by name, filter by company/city)
4. Handles API errors gracefully (timeouts, bad status codes, connection issues)

Run it with:  python api_integration.py
"""

import requests
import json

BASE_URL = "https://jsonplaceholder.typicode.com"
TIMEOUT_SECONDS = 10


# ------------------------------------------------------------------
# 1. FETCH DATA FROM THE API
# ------------------------------------------------------------------
def fetch_users():
    """
    Calls the JSONPlaceholder API and returns a list of user records.
    Returns None if anything goes wrong (network issue, bad response, etc.)
    """
    url = f"{BASE_URL}/users"

    try:
        response = requests.get(url, timeout=TIMEOUT_SECONDS)
        response.raise_for_status()   # raises an error for 4xx / 5xx status codes
        data = response.json()        # parse JSON string -> Python list of dicts
        print(f"[OK] Fetched {len(data)} users from the API")
        return data

    except requests.exceptions.Timeout:
        print("[ERROR] The API took too long to respond (timeout).")
    except requests.exceptions.ConnectionError:
        print("[ERROR] Could not connect to the API. Check your internet connection.")
    except requests.exceptions.HTTPError as e:
        print(f"[ERROR] API returned an error status: {e}")
    except json.JSONDecodeError:
        print("[ERROR] API response was not valid JSON.")
    except requests.exceptions.RequestException as e:
        # catch-all for any other requests-related error
        print(f"[ERROR] Request failed: {e}")

    return None


def fetch_posts_for_user(user_id):
    """Fetch all posts written by a specific user (demonstrates a second endpoint)."""
    url = f"{BASE_URL}/posts"
    try:
        response = requests.get(url, params={"userId": user_id}, timeout=TIMEOUT_SECONDS)
        response.raise_for_status()
        return response.json()
    except requests.exceptions.RequestException as e:
        print(f"[ERROR] Could not fetch posts for user {user_id}: {e}")
        return []


def demo_error_handling():
    """Deliberately call a URL that doesn't exist, to prove error handling works."""
    bad_url = f"{BASE_URL}/this-endpoint-does-not-exist"
    try:
        response = requests.get(bad_url, timeout=TIMEOUT_SECONDS)
        response.raise_for_status()
    except requests.exceptions.HTTPError as e:
        print(f"[EXPECTED ERROR] Hit a bad endpoint on purpose -> {e}")


# ------------------------------------------------------------------
# 2. FILTER / SEARCH LOGIC
# ------------------------------------------------------------------
def search_by_name(users, keyword):
    """Return users whose name contains the keyword (case-insensitive)."""
    keyword = keyword.lower()
    return [u for u in users if keyword in u.get("name", "").lower()]


def filter_by_city(users, city):
    """Return users who live in a given city."""
    return [u for u in users if u.get("address", {}).get("city", "").lower() == city.lower()]


def filter_by_company_keyword(users, keyword):
    """Return users whose company name contains the keyword."""
    keyword = keyword.lower()
    return [u for u in users if keyword in u.get("company", {}).get("name", "").lower()]


# ------------------------------------------------------------------
# 3. DISPLAY HELPER
# ------------------------------------------------------------------
def print_users(users, limit=10):
    """Pretty-print a short summary for each user (capped at `limit` results)."""
    if not users:
        print("No matching users found.")
        return

    for u in users[:limit]:
        name = u.get("name", "Unknown")
        email = u.get("email", "N/A")
        city = u.get("address", {}).get("city", "N/A")
        company = u.get("company", {}).get("name", "N/A")
        print(f"- {name} | Email: {email} | City: {city} | Company: {company}")

    if len(users) > limit:
        print(f"...and {len(users) - limit} more result(s) not shown")


# ------------------------------------------------------------------
# MAIN: demo run showing every feature in action
# ------------------------------------------------------------------
def main():
    users = fetch_users()

    if users is None:
        print("[STOP] No data to work with, exiting.")
        return

    print("\n=== Search: users with 'ka' in their name ===")
    print_users(search_by_name(users, "ka"))

    print("\n=== Filter: users in city 'Gwenborough' ===")
    print_users(filter_by_city(users, "Gwenborough"))

    print("\n=== Filter: users whose company name contains 'Group' ===")
    print_users(filter_by_company_keyword(users, "Group"))

    print("\n=== Posts written by the first user ===")
    first_user = users[0]
    posts = fetch_posts_for_user(first_user["id"])
    print(f"{first_user['name']} has written {len(posts)} post(s)")
    if posts:
        print(f"First post title: \"{posts[0]['title']}\"")

    print("\n=== Error handling demo ===")
    demo_error_handling()

    print("\n[DONE] API integration demo finished.")


if __name__ == "__main__":
    main()

