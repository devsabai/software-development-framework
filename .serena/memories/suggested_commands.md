# Suggested commands
- From repository root: python -B -m unittest discover -s tests -v (local helper synthetic tests, 12 passed 2026-11-26).
- Local pilot read-only plan: python manager/pilot.py plan --project <existing-directory> --package <trusted-local-package>; status: python manager/pilot.py status --project <existing-directory>. Apply only after explicit approval: python manager/pilot.py apply --project <existing-directory> --package <same-package> --approve <planDigest>. See manager/README.md; don't install docs examples or modify real projects without approval.
- Git: git status --short --branch; git diff --check; git diff --cached --check. No push without explicit authorization.
- Serena references on Windows: cmd /c "set PYTHONIOENCODING=utf-8&& serena memories check".
- No application build/run commands or PM/RE workflow tests yet. See mem:task_completion.
