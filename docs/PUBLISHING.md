# Finish publication

The owner approved **Public** visibility. The local repository is prepared for `wbc-cross-laboratory-generalisation`; publication still needs an authenticated GitHub connection.

Install and connect the GitHub integration offered in the chat, then return to the same chat. The remaining steps are to verify the account, check whether the proposed repository already exists, use a privacy-safe verified commit identity, create the public repository if absent, push the reviewed files and verify the resulting GitHub URL/visibility. Do not overwrite an existing repository or force-push.

Before the first commit, run:

```bash
python scripts/verify_repository.py
python -m unittest discover -s tests -v
```

Review `git diff --cached --stat` and `git status`. No dataset, checkpoint, private report original, or executed notebook belongs in the commit. After successful publication, update `PUBLICATION_AUDIT.md` with the actual repository URL and verification status.
