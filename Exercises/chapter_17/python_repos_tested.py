import requests

def get_repos_info():
    """Get information about Python repositories on GitHub."""
    # Make an API call and check the response.
    url = "https://api.github.com/search/repositories"
    url += "?q=language:python+sort:stars+stars:>10000"


def get_response_dict(response):
    """Convert the response object to a dictionary."""


def show_repos_info(response_dict):
    """Show information about the returned repositories."""

def get_repo_dicts(response_dict):
    """Return list of dictionaries, one for each repository."""

def show_repo_dicts_info(repo_dicts):
    """Summarize information about repositories."""

    for repo_dict in repo_dicts:
