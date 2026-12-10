import requests
import json

# Get all users
users_response = requests.get("https://jsonplaceholder.typicode.com/users")
users_response.raise_for_status()

users = users_response.json()

print("Users:", len(users))


# Get posts of user 1
posts_response = requests.get(
    "https://jsonplaceholder.typicode.com/posts",
    params={"userId": 1}
)
posts_response.raise_for_status()

posts = posts_response.json()

print("Posts by user 1:", len(posts))


# Create a new post
new_post = {
    "title": "HTTP report",
    "body": "Done",
    "userId": 1
}

create_response = requests.post(
    "https://jsonplaceholder.typicode.com/posts",
    json=new_post
)

create_response.raise_for_status()

created_post = create_response.json()

print("Created:", create_response.status_code, created_post["id"])


# Check user 99
try:
    user_response = requests.get(
        "https://jsonplaceholder.typicode.com/users/99"
    )
    user_response.raise_for_status()

except requests.exceptions.HTTPError:
    print("User 99 not found")


# Save report
report = {
    "users": len(users),
    "posts_by_user_1": len(posts),
    "created_post_id": created_post["id"]
}

with open("report.json", "w") as file:
    json.dump(report, file, indent=4)

print(report)
