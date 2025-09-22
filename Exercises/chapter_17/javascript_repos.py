import requests
import plotly.express as px


# Make an API call and check the response.
url = "https://api.github.com/search/repositories"
url += "?q=language:javascript+sort:stars+stars:>10000"

# Process overall results.

# Process repository information.

for repo_dict in repo_dicts:
    # Turn repo names into active links.

    # Build hover texts.

# Make visualization.
