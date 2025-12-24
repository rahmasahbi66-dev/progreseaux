from netmiko import ConnectHandler

cisco = {
    "device_type": "cisco_iosxe",
    "host": "sandbox-iosxe-latest-1.cisco.com",
    "username": "admin",
    "password": "C1sco12345",
    "port": 22
}

net_connect = ConnectHandler(**cisco)

print("\n--- Heure du routeur ---")
print(net_connect.send_command("show clock"))

interfaces = net_connect.send_command("show ip interface brief")
with open("interfaces.txt", "w") as f:
    f.write(interfaces)

print("interfaces.txt créé")

config = [
    "interface loopback8",
    "ip address 10.8.8.8 255.255.255.240"
]
print(net_connect.send_config_set(config))

net_connect.disconnect()
