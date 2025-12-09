# Installation Guide

## Prerequisites

- Ansible 2.9 or higher
- Python 3.x
- Network access to Palo Alto firewall management interface

## Installation Steps

### 1. Install Ansible Collection

Install the Palo Alto Networks Ansible collection:

```bash
ansible-galaxy collection install -r collections/requirements.yml
```

Or install directly:

```bash
ansible-galaxy collection install paloaltonetworks.panos
```

### 2. Install Python Dependencies

```bash
pip install -r requirements.txt
```

### 3. Verify Installation

Verify the collection is installed:

```bash
ansible-galaxy collection list | grep paloaltonetworks
```

You should see `paloaltonetworks.panos` listed.

## Usage

After installation, you can run the evaluation playbook:

```bash
ansible-playbook evaluate_stig.yml \
  -e "palo_alto_ip=192.168.1.1" \
  -e "palo_alto_username=admin" \
  -e "palo_alto_password=your_password"
```

## Troubleshooting

### Collection Not Found

If you get an error about the collection not being found:

```bash
# Install the collection
ansible-galaxy collection install paloaltonetworks.panos

# Or install from requirements file
ansible-galaxy collection install -r collections/requirements.yml
```

### Module Import Errors

If you get import errors, ensure the collection is installed in the correct location:

```bash
# Check collection path
ansible-config dump | grep COLLECTIONS_PATHS

# Install to user location if needed
ansible-galaxy collection install paloaltonetworks.panos -p ~/.ansible/collections
```

### API Connection Issues

- Verify network connectivity to the firewall
- Check that REST API is enabled on the firewall
- Verify credentials are correct
- Check firewall logs for API access attempts

