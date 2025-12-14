import ipaddress

def subnet_analysis(ip, cidr):
    net = ipaddress.ip_network(f"{ip}/{cidr}", strict=False)

    subnets = []
    for s in net.subnets(new_prefix=cidr):
        subnets.append({
            "network": str(s.network_address),
            "broadcast": str(s.broadcast_address),
            "hosts": s.num_addresses - 2
        })

    return {
        "ip": ip,
        "class": ip_class(ip),
        "private": net.is_private,
        "subnet_mask": str(net.netmask),
        "wildcard": str(net.hostmask),
        "network": str(net.network_address),
        "broadcast": str(net.broadcast_address),
        "first": str(list(net.hosts())[0]),
        "last": str(list(net.hosts())[-1]),
        "hosts": net.num_addresses - 2,
        "subnets": subnets
    }

def ip_class(ip):
    f = int(ip.split(".")[0])
    if f <= 126: return "A"
    if f <= 191: return "B"
    if f <= 223: return "C"
    return "D/E"
