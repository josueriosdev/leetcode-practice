# Level 3: users with storage limits

About 15 minutes. Everything from levels 1 and 2 still applies.

### `add_user(user_id, capacity) -> bool`
Add a user who may store up to `capacity` bytes in total. Return `False`,
and change nothing, if the user already exists. Return `True` otherwise.

### `add_file_by(user_id, name, size) -> int | None`
Add a file owned by `user_id`. Return the user's remaining capacity after
adding it. Return `None`, and change nothing, if the user does not exist, the
name is already taken, or the file would put the user over capacity.

### `merge_user(target_user_id, source_user_id) -> int | None`
Move all of the source user's files to the target user, add the source's
capacity to the target's capacity, and remove the source user. The target's
remaining capacity goes up by exactly the source's remaining capacity. Return
the target's remaining capacity. Return `None`, and change nothing, if either user
does not exist or they are the same user.

## Rules that change

- Files added with level 1's `add_file` belong to an admin with no capacity
  limit. The admin is not a user, so `add_file_by("admin", ...)` returns `None`
  unless someone created a user called `"admin"`. Such a user is an ordinary
  user and does not own the admin's files.
- `delete_file` frees the space for whoever owned the file.
- `get_n_largest` still covers every file, whoever owns it.
- A removed user can be added again later, as a new user with no files.

## Example

| call | returns |
|---|---|
| `add_user("u1", 100)` | `True` |
| `add_file_by("u1", "a", 60)` | `40` |
| `add_file_by("u1", "b", 50)` | `None` (over capacity) |
| `add_user("u2", 30)` | `True` |
| `add_file_by("u2", "b", 10)` | `20` |
| `merge_user("u1", "u2")` | `60` |
| `delete_file("b")` | `10` |
| `add_file_by("u1", "c", 70)` | `0` |
