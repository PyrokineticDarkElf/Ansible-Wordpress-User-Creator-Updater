# 🚀 Ansible WordPress User Creator & Updater

A powerful and flexible Ansible playbook designed to automate the management of WordPress users. It handles bulk creation and updates of users using `WP-CLI`, featuring a unique dictionary-based username generator with customizable word lists and random number suffixes.

---

## ✨ Features

- **Bulk Processing**: Import hundreds of users from multiple CSV files.
- **Smart Generation**: Generates creative, unique usernames (e.g., `sassy-wolf-42`) to avoid predictable patterns.
- **Flexible Overrides**: Define global settings per CSV file or override individual user roles.
- **Preflight Checks**: Validates your CSV data and WordPress environment before making changes.
- **Secure by Default**: Designed to run safely, with example configurations for sensitive data.

---

## 📋 Prerequisites

Before running the playbook, ensure the target servers have:
- **WP-CLI** installed and accessible.
- **Python 3** installed.
- SSH access with appropriate permissions to run `wp` commands.

On your local machine:
- **Ansible** 2.10+
- **Python 3** (used for the name generation script).

---

## 🛠️ Setup & Installation

1. **Clone the repository**:
   ```bash
   git clone <repository-url>
   cd Ansible-Wordpress-User-Creator-Updater
   ```

2. **Configure your environment**:
   - Copy `hosts.ini.example` to `hosts.ini` and add your server details.
   - Copy `config/vars.yml.example` to `config/vars.yml` (this file is gitignored for security).

3. **Prepare your user data**:
   - Place your CSV files in the `users/` directory.
   - Refer to `users.csv.example` for the expected format.

---

## ⚙️ Configuration (`config/vars.yml`)

The primary configuration happens in `config/vars.yml`. Here are the key settings:

| Variable | Description | Default |
| :--- | :--- | :--- |
| `wp_path` | The path to your WordPress root (e.g., `public_html`). | `"public_html"` |
| `generate_random_number` | Whether to append a random 2-digit number (00-99). | `true` |
| `selected_dictionaries` | List of word lists to use for name generation. | `["feelings", "animals"]` |
| `users` | A list of CSV files and their specific overrides. | (See below) |

### Overriding Settings per File:
```yaml
users:
  - file: "team.csv"
    dictionaries: ["adjectives", "animals"] # Custom words for this file
    overrides:
      role: "editor"
      send_email: true
  - file: "subscribers.csv"
    overrides:
      role: "subscriber"
```

---

## 🏷️ Username Generation

The playbook uses a custom Python script (`scripts/generate_names/generate.py`) to create unique logins.

### Word Lists (Dictionaries)
Dictionaries are stored in `scripts/generate_names/dictionaries/` as `.js` files. You can create your own lists:
```javascript
export const myCustomList = [
    "word1",
    "word2",
    "word3"
]
```

### Generator Usage (CLI)
You can test the generator manually:
```bash
# Generate 10 names using Pokemon lists with numbers
python3 scripts/generate_names/generate.py 10 -d pokemon-gen-1 pokemon-type -n
```

---

## 📊 CSV Format

Your CSV files should include the following headers:
`first_name`, `last_name`, `email`, `role`, `send_email`, `description`

- **Required**: `first_name`, `last_name`, `email`.
- **Optional**: `role` (defaults to `subscriber`), `send_email` (defaults to `false`), `description`.

---

## 🚀 Running the Playbook

Once configured, launch the automation with:

```bash
ansible-playbook -i hosts.ini playbook.yml
```

---

## 🔒 Security Notes
- `config/vars.yml` and `hosts.ini` are gitignored to prevent accidental commits of credentials or server IPs.
- Always use the `.example` files as templates for new setups.

