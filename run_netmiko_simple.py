from netmiko import ConnectHandler

# Configuration pour Cisco sandbox
cisco = {
    "device_type": "cisco_ios",
    "host": "sandbox-iosxe-latest-1.cisco.com",  # Host du sandbox
    "username": "developer",                     # Nom d'utilisateur fourni par Cisco
    "password": "C1sco12345!",                   # Mot de passe par défaut du sandbox
    "port": 22,                                  # Port SSH
    "secret": "C1sco12345!",                     # Mot de passe enable (si nécessaire)
}

# Connexion SSH
net_connect = ConnectHandler(**cisco)

# Passage en mode privilégié
net_connect.enable()

# Exécuter une commande
output = net_connect.send_command("show version")
print(output)

# Fermer la connexion
net_connect.disconnect()
