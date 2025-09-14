import pulumi
from components.salt_minion import SaltMinion

config = pulumi.Config()
master_host = config.require("master_host")
new_minion_name = config.require("new_minion_name")
salt_minion_host = config.require("salt_minion_host")
grains = config.get_object("grains") # Read grains from Pulumi config

# Create a new Salt Minion
salt_minion = SaltMinion(
    "salt-minion",
    master_host=master_host,
    new_minion_name=new_minion_name,
    salt_minion_host=salt_minion_host,
    grains=grains # Pass grains to the component
)