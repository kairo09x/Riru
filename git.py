import os
import config
from git import Repo
from git.exc import GitCommandError, InvalidGitRepositoryError

def update_repo():
    REPO_LINK = config.UPSTREAM_REPO
    UPSTREAM_BRANCH = "main" # Aapki branch ka naam
    
    try:
        repo = Repo()
        print("Git Client Found.")
    except InvalidGitRepositoryError:
        repo = Repo.init()
        if "origin" in repo.remotes:
            origin = repo.remote("origin")
        else:
            origin = repo.create_remote("origin", REPO_LINK)
        origin.fetch()
        repo.create_head(UPSTREAM_BRANCH, origin.refs[UPSTREAM_BRANCH])
        repo.heads[UPSTREAM_BRANCH].checkout(True)

    nrs = repo.remote("origin")
    nrs.fetch(UPSTREAM_BRANCH)
    try:
        nrs.pull(UPSTREAM_BRANCH)
        print("Latest updates pulled from GitHub.")
    except GitCommandError:
        repo.git.reset("--hard", "FETCH_HEAD")
