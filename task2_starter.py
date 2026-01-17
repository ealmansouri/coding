#!/usr/bin/env python3
"""
Task 2: Interface Details Extractor
Extract detailed information about all interfaces including
name, description, IP address, subnet mask, and status
"""

def parse_interface_details(filename):
    """
    Parse router configuration and extract detailed interface information.

    Args:
        filename (str): Path to the router configuration file

    Returns:
        list: List of dictionaries, each containing interface details
    """
    interfaces = []
    current_interface = None

    with open(filename, 'r') as f:
        for line in f:
            line = line.strip()

            # TODO: Detect when we enter an interface block
            # Hint: if line.startswith('interface '):

            # TODO: Extract interface name

            # TODO: Extract description (lines starting with ' description ')

            # TODO: Extract IP address and subnet mask
            # Hint: Look for ' ip address '

            # TODO: Determine if interface is shutdown
            # Hint: Look for ' shutdown' vs ' no shutdown'

            # TODO: When you hit a line starting with '!' and have a current_interface,
            # add it to the interfaces list and reset current_interface

            pass

    return interfaces


def main():
    config_file = 'sample_router_config.txt'

    interfaces = parse_interface_details(config_file)

    print(f"Found {len(interfaces)} interfaces:\n")

    for intf in interfaces:
        print(f"Interface: {intf.get('name', 'Unknown')}")
        print(f"  Description: {intf.get('description', 'N/A')}")
        print(f"  IP Address: {intf.get('ip_address', 'N/A')}")
        print(f"  Subnet Mask: {intf.get('subnet_mask', 'N/A')}")
        print(f"  Status: {intf.get('status', 'N/A')}")
        print()


if __name__ == "__main__":
    main()
