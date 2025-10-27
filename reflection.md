# Reflection

**1. Which issues were the easiest to fix, and which were the hardest? Why?**
- *Easiest:* Fixing naming-style violations and adding docstrings were the simplest changes since they required only minor edits and had no effect on program logic.
- *Hardest:* Removing the `global` variable and refactoring the code to pass `stock_data` between functions was the most challenging. It required adjusting multiple function signatures and the main logic to maintain correct data flow.

---

**2. Did the static analysis tools report any false positives? If so, describe one example.**
- Yes. Pylint flagged missing docstrings for short, self-explanatory helper functions that didn’t strictly need documentation. Although technically correct, these warnings felt excessive for such small functions.

---

**3. How would you integrate static analysis tools into your actual software development workflow?**
- Integrate **Pylint**, **Flake8**, and **Bandit** into a **continuous-integration (CI)** pipeline, such as GitHub Actions, so each push or pull request is automatically analyzed.
- Run the tools locally in a **pre-commit hook** using tools like *pre-commit* to catch issues before code is committed.
- Enforce a minimum quality score (e.g., Pylint ≥ 9/10) to maintain consistent standards across the team.

---

**4. What tangible improvements did you observe in the code quality, readability, or potential robustness after applying the fixes?**
- The refactored code became modular, more maintainable, and free of side effects.
- Removing `eval()` and using proper exception handling improved security and reliability.
- Enforcing PEP 8 style and adding docstrings enhanced readability and consistency.
- Overall, the program is cleaner, safer, and easier to extend or debug in future updates.
