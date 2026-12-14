# Publication and future updates

The project is published publicly at [ammargoes100/wbc-cross-laboratory-generalisation](https://github.com/ammargoes100/wbc-cross-laboratory-generalisation), using GitHub Desktop.

For future updates, open this local repository in GitHub Desktop, review the changed files, enter a descriptive commit summary, commit to `main`, then use **Push origin**.

Before committing, run:

```bash
python scripts/verify_repository.py
python -m unittest discover -s tests -v
```

Do not add datasets, checkpoints, private report originals or executed notebooks. Review new numerical results against their source evidence before publishing. Never force-push over another contributor's work.
