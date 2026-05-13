# LockEnv: Shadow Environment Guard

**LockEnv** is a security tool designed to neutralize Python supply chain attacks targeting sensitive environment variables. It turns the common `.pth` (path configuration) vulnerability into a defensive "Shadow Environment" mechanism.

## Why this exists
Malicious Python packages often use `.pth` files to execute code the moment the Python interpreter starts. This malicious code typically scans for `.env` files or cloud credentials and exfiltrates them immediately.

**LockEnv** disrupts this by:
1.  **Removing Plaintext Secrets**: Deleting `.env` files entirely.
2.  **Encrypted Vaults**: Storing secrets in an encrypted binary "vault" file.
3.  **Stealth Hydration**: Using its own `.pth` hook to decrypt and inject these secrets directly into `os.environ` in memory at startup.
4.  **Hardware Binding**: Optionally locking the vault to your specific machine's fingerprint (Hostname, OS, and Machine-ID), making stolen vaults useless on other hardware.

## Command Line Interface (CLI)

The `lockenv-vault` utility is provided to manage your encrypted vaults.

### Actions

#### `encrypt`
Create a new vault from a JSON string.
```bash
lockenv-vault encrypt "my-passphrase" shadow.vault '{"API_KEY": "sk-123"}' --hw-bind
```

#### `update`
Add or update keys in an existing vault using a JSON string.
```bash
lockenv-vault update "my-passphrase" shadow.vault '{"DB_PASS": "secret"}'
```

#### `import`
Import all secrets from an existing `.env` file into a vault.
```bash
lockenv-vault import "my-passphrase" shadow.vault .env --hw-bind
```

#### `inspect`
List the keys present in a vault without revealing their values.
```bash
lockenv-vault inspect "my-passphrase" shadow.vault
```

#### `decrypt`
Output the entire vault content as JSON.
```bash
lockenv-vault decrypt "my-passphrase" shadow.vault
```

### Options
- `--hw-bind`: (Optional) Locks the vault to the current machine's hardware fingerprint (Hostname, OS, and Machine-ID). If a vault was created with this flag, it can only be decrypted on the same hardware.

## Quick Start

### 1. Installation
```bash
git clone https://github.com/sanimesa/lockenv
cd lockenv
pip install .
```
*Note: The installation automatically deploys the `.pth` hook to your site-packages. No manual copying required.*

### 2. Create a Hardware-Bound Vault
Convert your existing `.env` secrets into an encrypted vault locked to your machine:
```bash
# This will create shadow.vault in the current directory
lockenv-vault import "" shadow.vault .env --hw-bind
```
*Note: You can now safely delete your `.env` file.*

### 3. Update or Add New Secrets
You can add more secrets to an existing vault at any time:
```bash
# Add a single secret via JSON
lockenv-vault update "" shadow.vault '{"NEW_KEY": "new_value"}' --hw-bind

# Or import from another .env file
lockenv-vault import "" shadow.vault additional.env --hw-bind
```

### 4. Verify
Any Python script run in a directory containing `shadow.vault` will now have its environment automatically hydrated.

## Features
- **Zero-Touch Installation**: Automatically deploys the startup hook.
- **Zero-Touch Hydration**: No need to call `load_dotenv()` or modify your application code.
- **Relative Path Support**: Automatically looks for `shadow.vault` in the current working directory.
- **Hardware Binding**: Semi-immutable machine properties (Linux machine-id, etc.) serve as the decryption key.
- **Migration Utility**: Easily import existing `.env` files.

---
*Developed by Shuvro & Paprika 🌶️*
