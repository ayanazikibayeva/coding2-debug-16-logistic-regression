"""Display your Homework 4 mark: uv run python show_grade.py."""

from hashlib import sha256

SALT = "3fd4a422e5a1c5cc07295280f831031f"
GRADE_HASH = "93c068d61eda4446145a9ff453346481e964da7f166bfd6af4d2383b826f4ad9"

# Match the stored hash against possible whole- and half-point marks.
for half_points in range(201):
    mark = f"{half_points / 2:g}"
    candidate = sha256(f"{SALT}:{mark}".encode("utf-8")).hexdigest()
    if candidate == GRADE_HASH:
        print(f"Homework 4: {mark}/100")
        break
else:
    raise RuntimeError("The mark could not be verified. Please contact the instructor.")
