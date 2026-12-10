# Level 4: backup and restore

About 15 minutes. Everything from levels 1 to 3 still applies.

### `backup_user(user_id) -> int | None`
Save a copy of the user's current files (names and sizes). Return how many
files were saved. A new backup replaces the user's previous one. Return
`None` if the user does not exist.

### `restore_user(user_id) -> int | None`
Put the user's files back to how they were at their last backup, in two
steps.

1. Delete every file the user owns right now.
2. Re-add each file from the backup, unless another user or the admin now owns
   a file with that name. Those files are skipped.

Return how many files were restored. If the user never made a backup, they end
up with no files and the result is `0`. The user's capacity does not change.
Return `None` if the user does not exist.

## Other rules

- When a user is merged into another, the source user's backup is removed
  with it. The target keeps its own backup, which does not include the merged
  files.
- A user that was removed and added again does not have the old backup.

## Example

| call | returns |
|---|---|
| `add_user("u", 100)` | `True` |
| `add_file_by("u", "a", 10)` | `90` |
| `add_file_by("u", "b", 20)` | `70` |
| `backup_user("u")` | `2` |
| `delete_file("a")` | `10` |
| `add_file("a", 5)` | `True` (now owned by the admin) |
| `add_file_by("u", "c", 30)` | `50` |
| `restore_user("u")` | `1` (`b` comes back, `a` is skipped, `c` is gone) |
| `get_file_size("c")` | `None` |
| `get_file_size("a")` | `5` |
