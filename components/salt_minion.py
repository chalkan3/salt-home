import pulumi
import yaml
from pulumi_command import local

class SaltMinion(pulumi.ComponentResource):
    def __init__(self, name, master_host, new_minion_name, salt_minion_host, grains: dict = None, opts=None):
        super().__init__('custom:resource:SaltMinion', name, {}, opts)

        # Build the configuration dictionary
        config_data = {
            'master': master_host,
            'id': new_minion_name # Explicitly set minion ID
        }
        if grains:
            config_data['grains'] = grains
        
        # Convert the dictionary to a YAML string for the config file
        config_yaml = yaml.dump(config_data)

        # This script now handles the entire setup process idempotently.
        script = f"""
            # Check if the container exists, if not create it
            if ! sudo salt '{salt_minion_host}' cmd.run 'incus info {new_minion_name}'; then
                sudo salt '{salt_minion_host}' cmd.run 'incus launch images:ubuntu/22.04 {new_minion_name} --profile default'
                sleep 10 # Wait for container to initialize before running commands
            fi

            # Update package list and install salt-minion
            sudo salt '{salt_minion_host}' cmd.run 'incus exec {new_minion_name} -- apt-get update'
            sudo salt '{salt_minion_host}' cmd.run 'incus exec {new_minion_name} -- apt-get install -y salt-minion'

            # Safely create a configuration file in minion.d using a here-doc.
                    
            # Safely create a configuration file in minion.d using a here-doc.
            # Salt minions automatically include configuration files from the minion.d directory.
            sudo salt '{salt_minion_host}' cmd.run "incus exec {new_minion_name} -- bash -c 'cat > /etc/salt/minion.d/99-pulumi-config.conf <<EOF\n{config_yaml}EOF'"

            # Enable and restart the salt-minion service to apply changes
            sudo salt '{salt_minion_host}' cmd.run 'incus exec {new_minion_name} -- systemctl enable --now salt-minion'
            sudo salt '{salt_minion_host}' cmd.run 'incus exec {new_minion_name} -- systemctl restart salt-minion'
        """

        # A single command to manage the Salt Minion lifecycle.
        manage_minion = local.Command(
            f'{name}-manage-minion',
            create=script,
            update=script,
            delete=f"sudo salt-key -d {new_minion_name} -y && sudo salt '{salt_minion_host}' cmd.run 'incus remove {new_minion_name} --force'",
            opts=pulumi.ResourceOptions(parent=self)
        )

        
