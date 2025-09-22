import requests


# Make an API call and check the response.
url = "https://api.github.com/search/repositories"
url += "?q=language:python+sort:stars+stars:>10000"

headers = {"Accept": "application/vnd.github.v3+json"}

# Convert the response object to a dictionary.

# Explore information about the repositories.

for repo_dict in repo_dicts:
