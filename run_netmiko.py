from netmiko import ConnectHandler

router = {
    "device_type": "cisco_ios",
    "host": "sandbox-iosxe-latest-1.cisco.com",
    "username": "admin",
    "password": "Cisco123",
    "secret": "Cisco123",
    "port": 22,
}

connection = ConnectHandler(**router)
connection.enable()

print("=== Date du routeur ===")
print(connection.send_command("show clock"))

interfaces = connection.send_command("show ip interface brief")

with open("interfaces.txt", "w") as f:
    f.write(interfaces)

config_commands = [
    "interface loopback0",
    "ip address 10.0.0.1 255.255.255.240",
    "no shutdown"
]

connection.send_config_set(config_commands)
connection.disconnect()
