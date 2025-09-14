# 🚀 Salt Home Infrastructure with Pulumi 🚀

Welcome to the `salt-home` repository! This project uses [Pulumi](https://www.pulumi.com/) to manage infrastructure declaratively, allowing you to provision, update, and destroy resources efficiently and repeatably.

## 😴 Prerequisites

Before you begin, make sure you have the following installed:

*   **Python 3.x**: The runtime environment for your Pulumi code.
*   **Pip**: Python package manager.
*   **Pulumi CLI**: The Pulumi command-line tool.
*   **Cloud Credentials**: Configure your credentials for the cloud provider you are using (e.g., AWS, Azure, GCP).

## 🛠️ Environment Setup

1.  **Clone the Repository:**
    ```bash
    git clone <YOUR_REPOSITORY_URL>
    cd salt-home
    ```

2.  **Create and Activate the Virtual Environment:**
    ```bash
    python3 -m venv venv
    source venv/bin/activate
    ```

3.  **Install Dependencies:**
    ```bash
    pip install -r requirements.txt
    ```

4.  **Log in to Pulumi:**
    ```bash
    pulumi login
    ```
    If you are using a local state backend or a specific cloud service, adjust this command as needed.

## 🚀 Managing Infrastructure

Pulumi commands must be executed with `sudo` to ensure the necessary permissions to provision resources on the system.

### 🌟 Create (Deploy) Infrastructure

To provision your infrastructure for the first time, use the `pulumi up` command. This will create all resources defined in your Pulumi code.

```bash
sudo pulumi up
```

**Important:** During execution, Pulumi will display an execution plan. Review it carefully and type `yes` to confirm and apply the changes.

### 🔄 Update Infrastructure

If you make changes to your Pulumi code (e.g., add a new resource, modify properties of an existing resource), use `pulumi up` again to apply these updates.

```bash
sudo pulumi up
```

**Important:** Just like during creation, review the execution plan and confirm with `yes`.

### 🗑️ Destroy Infrastructure

To remove all resources provisioned by this Pulumi project, use the `pulumi destroy` command. **Caution:** This action is irreversible and will remove all resources associated with the current stack.

```bash
sudo pulumi destroy
```

**Important:** Pulumi will ask for explicit confirmation. Type `yes` to proceed with the destruction.

### 🔑 Accepting Keys

After provisioning certain resources (such as virtual machines or instances with SSH access), it may be necessary to accept keys or configure access. Be sure to follow the specific instructions from your cloud provider or the provisioned resource to securely manage keys.

---

Made with ❤️ and Pulumi.