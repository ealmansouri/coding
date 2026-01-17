#!/usr/bin/env python3
"""
Task 1: Basic Configuration Parsing
Extract hostname, interface names, and count interfaces
"""

def parse_router_config(filename):
    """
    Parse a router configuration file and extract basic information.

    Args:
        filename (str): Path to the router configuration file

    Returns:
        dict: Dictionary containing hostname, interfaces list, and interface count
    """
    hostname = None
    interfaces = []

    # TODO: Open and read the configuration file
    # Hint: Use 'with open(filename, 'r') as f:'

    # TODO: Loop through each line in the file
    # Hint: for line in f:

    # TODO: Find the hostname
    # Hint: Look for lines starting with "hostname "

    # TODO: Find all interfaces
    # Hint: Look for lines starting with "interface "

    # TODO: Return the results as a dictionary
    return {
        'hostname': hostname,
        'interfaces': interfaces,
        'interface_count': len(interfaces)
    }


def main():
    config_file = 'sample_router_config.txt'

    result = parse_router_config(config_file)

    print(f"Hostname: {result['hostname']}")
    print(f"\nInterfaces found: {result['interface_count']}")
    print("\nInterface list:")
    for interface in result['interfaces']:
        print(f"  - {interface}")


if __name__ == "__main__":
    main()
