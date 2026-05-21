import requests
try:
    response = requests.get("https://api.npoint.io/c790b4d5cab58020d391", timeout=5)
    all_posts = response.json()
except requests.RequestException:
    all_posts = []

POSTS_MAP = {item["id"]: item for item in all_posts}



def get_post(post_id):
    return POSTS_MAP.get(post_id)