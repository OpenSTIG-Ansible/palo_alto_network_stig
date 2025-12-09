# Palo Alto Networks STIG Automated Evaluation Role

This Ansible role performs automated STIG compliance checks on Palo Alto Networks firewalls and generates CKLB format output files.

## Requirements

- Ansible 2.9+
- Python 3.x
- Palo Alto Networks Ansible collection (`paloaltonetworks.panos`)
- Access to the STIG XCCDF XML file
- Network access to Palo Alto firewall management interface

## Role Variables

### Required Variables
- `palo_alto_ip`: IP address or hostname of Palo Alto device
- `palo_alto_username`: Username for API authentication (or use `palo_alto_api_key`)
- `palo_alto_password`: Password for API authentication (or use `palo_alto_api_key`)

### Optional Variables
- `palo_alto_api_key`: API key (if provided, username/password not needed)
- `palo_alto_validate_certs`: Validate SSL certificates (default: false)
- `palo_alto_port`: HTTPS port for API (default: 443)
- `stig_xccdf_file`: Path to STIG XCCDF XML file
- `stig_asset_hostname`: Hostname of the asset being evaluated (used for output filename)
- `stig_asset_ip`: IP address of the asset
- `stig_asset_mac`: MAC address of the asset
- `stig_evaluator_name`: Name of the evaluator
- `stig_evaluator_org`: Organization of the evaluator
- `stig_evaluator_email`: Email of the evaluator

## Usage

### Basic Usage

```yaml
- hosts: localhost
  roles:
    - role: palo_alto_stig_eval
      vars:
        palo_alto_ip: "192.168.1.1"
        palo_alto_username: "admin"
        palo_alto_password: "password"
```

### With API Key

```yaml
- hosts: localhost
  roles:
    - role: palo_alto_stig_eval
      vars:
        palo_alto_ip: "192.168.1.1"
        palo_alto_api_key: "your_api_key"
```

## Output

The role generates CKLB content as a fact (`cklb_content`) that can be written to a file. The playbook automatically generates a filename based on the device hostname and STIG name (e.g., `firewall01_PAN-NDM-STIG-V3R3.cklb`).

## Dependencies

- `paloaltonetworks.panos` Ansible collection

## License

See LICENSE file in the repository root.
