# WP User Creator/Updater

This Ansible playbook creates/updates users in WordPress using `WP-CLI` and data found in the `users/*.csv` files.

## Usage

```bash
ansible-playbook -i hosts.ini playbook.yml
```

The playbook will create/update users in the WordPress instance(s) specified in the `hosts.ini` file.

Ensure you have the following files in the same directory as the playbook:
- `hosts.ini`
- `users/*.csv`

The users CSV file should be formatted as:
```csv
first_name,last_name,email,role,send_email,description
John,Smith,john@example.com,administrator,true,"I am a test user."
```

Missing columns will be filled with default values:
- `role`: `subscriber`
- `send_email`: `false`
- `description`: `""`

Overrides can be specified in the playbook file for `role` and `send_email`.

