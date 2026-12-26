# Solutions Directory

Welcome to the **SOLUTIONS** folder!

This directory is where workshop participants store their personal copies of the arena challenges, puzzles, and bug fixes without stepping on each other's toes.

## How to Set Up Your Solutions

1. **Fork & clone** this repository to your computer.
2. In the repository root, run:
   ```bash
   python my_dir_setup.py
   ```
3. The script will automatically detect your GitHub username from your remote origin and generate your folder:
   ```text
   SOLUTIONS/<your-github-username>_solutions/
   ├── basics/
   ├── intermediate/
   ├── advanced/
   ├── miscellaneous/
   └── assets/
   ```
4. Work on the code inside your personal folder, fix the bugs, pass the testcases, run the boss levels, commit your changes, and open a Pull Request!
5. Remember: Don't edit files in the root `arena/` directly—keep your changes inside `SOLUTIONS/<your-github-username>_solutions/` so everyone's work stays clean and conflict-free.

## Pull Request Guidelines

Once you have completed your solutions, follow these guidelines before submitting a Pull Request.

### 1. Commit Messages

Use clear, descriptive commit messages that explain what your changes accomplish.

**Good examples:**
- `fix: correct syntax in hello_world.py`
- `fix: resolve indentation error in loops.py`
- `feat: add solutions for basic Python challenges`
- `fix: correct variable naming in calculator.py`

**Avoid:**
- `changes`
- `final`
- `updated files`
- `my work`
- `done`

### 2. Pull Request Title

Keep your PR title short and meaningful.

Example:

`[Solutions] Add Python Basics Solutions - Your Name`

### 3. Pull Request Description

Every Pull Request must include:
- Your full name.
- Your college roll number.
- A brief description of the changes made.
- The challenges you have solved.
- Any additional information relevant to your submission.

Make sure your PR description is clear enough for maintainers to understand your contribution without having to inspect every file.

### 4. Before Submitting

- Ensure your solutions are inside your personal folder under `SOLUTIONS/`.
- Do not modify files in the root `arena/` directory.
- Verify that your Python files have valid syntax.
- Make sure your commits are meaningful and descriptive.
- Review your changes before submitting the PR.

**Remember:** A good contribution is not just about fixing the code. It is also about maintaining clean, readable and organized commits and Pull Requests.
