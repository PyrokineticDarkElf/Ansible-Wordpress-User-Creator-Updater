This task will update existing users in WordPress using WP-CLI and data found in the users/*.csv files.

The `wp user update` command uses the following arguments:

- `<user>`: The user login, user email or user ID of the user(s) to update.
- `[--role=<role>]`: The role of the user to update. Default: default role. Possible values include ‘administrator’, ‘editor’, ‘author’, ‘contributor’, ‘subscriber’.
- `[--display_name=<name>]`: The display name.
- `[--user_nicename=<nice_name>]`: A string that contains a URL-friendly name for the user. The default is the user’s username.
- `[--first_name=<first_name>]`: The user’s first name.
- `[--last_name=<last_name>]`: The user’s last name.
- `[--description=<description>]`: A string containing content about the user.
- `[--skip-email]`: Don’t send an email notification to the user.

We will use all the above arguments to update an existing user in WordPress.

## Overrides

All data will be taken from the csv files in the users directory, or global overrides in the playbook.yml file.
Overrides will be used if present, otherwise the CSV data will be used. Overrides are available for:
- *role*
- *skip-email* (remapped from `send-email`)