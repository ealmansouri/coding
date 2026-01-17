# Python Network Engineering Learning Tasks

These tasks will help you learn Python by working with real network configurations.

## Task 1: Basic Configuration Parsing
**Difficulty: Beginner**

Write a Python script that reads the `sample_router_config.txt` file and extracts:
- The hostname
- All interface names
- Count how many interfaces are configured

**Skills learned:**
- File I/O operations
- String manipulation
- Basic pattern matching

---

## Task 2: Interface Details Extractor
**Difficulty: Beginner-Intermediate**

Create a script that extracts detailed information about all interfaces:
- Interface name
- Description
- IP address and subnet mask
- Status (shutdown or no shutdown)

Output the data in a structured format (dictionary or list).

**Skills learned:**
- Multi-line parsing
- Data structures (lists, dictionaries)
- State tracking while parsing

---

## Task 3: IP Inventory Report
**Difficulty: Intermediate**

Build a script that:
1. Extracts all IP addresses from the configuration
2. Calculates the network address for each interface
3. Determines the number of usable hosts per subnet
4. Exports the results to a CSV file

**Bonus:** Use the `ipaddress` module for network calculations

**Skills learned:**
- Working with IP addresses
- CSV file creation
- Using Python standard libraries

---

## Task 4: Access List Analyzer
**Difficulty: Intermediate**

Parse all access lists (ACLs) and create a report showing:
- ACL name
- Number of permit rules
- Number of deny rules
- List all permitted destination ports
- Flag any "permit ip any any" rules (security risk)

**Skills learned:**
- Complex pattern matching
- Data analysis
- Security awareness

---

## Task 5: Configuration Validator
**Difficulty: Intermediate-Advanced**

Create a validation script that checks for:
- Interfaces with IP addresses but in "shutdown" state (potential misconfiguration)
- Use of weak SNMP community strings (public, private)
- Plaintext passwords (service password-encryption disabled)
- Interfaces without descriptions
- Generate a report with warnings and recommendations

**Skills learned:**
- Business logic implementation
- Best practices checking
- Report generation

---

## Task 6: Configuration Backup and Version Control
**Difficulty: Advanced**

Write a script that:
1. Reads multiple router configurations from a directory
2. Extracts key metadata (hostname, interfaces, routing protocols)
3. Creates a JSON database of all devices
4. Compares two versions of the same config and highlights changes

**Skills learned:**
- Working with multiple files
- JSON serialization
- Diff algorithms
- File system operations

---

## Task 7: Network Topology Mapper
**Difficulty: Advanced**

Build a script that:
1. Parses the routing protocol configuration (OSPF, BGP)
2. Extracts neighbor relationships
3. Creates a visual representation or graph data structure
4. Identifies which networks are being advertised

**Bonus:** Use libraries like `networkx` for graph visualization

**Skills learned:**
- Graph data structures
- Network protocol understanding
- Data visualization

---

## Getting Started

1. Start with Task 1 and work your way up
2. Use the `sample_router_config.txt` file provided
3. Test your scripts and handle edge cases
4. Try using regular expressions (regex) for pattern matching
5. Consider using libraries like `ciscoconfparse` for advanced parsing

## Useful Python Libraries for Network Engineers

- `re` - Regular expressions for pattern matching
- `ipaddress` - IP address manipulation
- `csv` - CSV file handling
- `json` - JSON data handling
- `ciscoconfparse` - Cisco configuration parsing
- `netmiko` - SSH to network devices (for real device interaction)
- `napalm` - Multi-vendor network automation
- `textfsm` - Template-based text parsing

Good luck with your Python learning journey!
