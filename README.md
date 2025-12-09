# Palo Alto Networks NDM STIG Evaluation

This repository contains an Ansible role and playbook to evaluate Palo Alto Networks Network Device Management (NDM) STIG compliance and generate CKLB format output files.

## Overview

The STIG evaluation role (`roles/palo_alto_stig_eval`) automatically connects to Palo Alto Networks firewalls, performs automated STIG compliance checks, and generates a CKLB format XML file that can be imported into STIG Viewer or other compliance tools.

## Requirements

- Ansible 2.9 or higher
- Python 3.x
- Palo Alto Networks Ansible collection (`paloaltonetworks.panos`)
- Access to the STIG XCCDF XML file (`checklist/U_PAN_NDM_STIG_V3R3_Manual-xccdf.xml`)

### Installation

See [documentation/INSTALL.md](documentation/INSTALL.md) for detailed installation instructions.

Quick install:

```bash
# Install Ansible collection
ansible-galaxy collection install paloaltonetworks.panos

# Install Python dependencies
pip install -r requirements.txt
```

## Quick Start

1. **Install dependencies:**

```bash
pip install -r requirements.txt
```

2. **Run automated STIG evaluation:**

```bash
ansible-playbook evaluate_stig.yml \
  -e "palo_alto_ip=192.168.1.1" \
  -e "palo_alto_username=admin" \
  -e "palo_alto_password=your_password"
```

Or use an API key:

```bash
ansible-playbook evaluate_stig.yml \
  -e "palo_alto_ip=192.168.1.1" \
  -e "palo_alto_api_key=your_api_key"
```

3. **Output:**

The playbook generates a CKLB file (`palo_alto_stig_results.cklb` by default) that can be imported into STIG Viewer.

## Directory Structure

```
.
├── checklist/
│   └── U_PAN_NDM_STIG_V3R3_Manual-xccdf.xml  # STIG XCCDF file
├── documentation/
│   ├── INSTALL.md                             # Installation guide
│   └── AUTOMATED_CHECKS.md                    # Automated checks documentation
├── roles/
│   └── palo_alto_stig_eval/                  # STIG evaluation role
│       ├── defaults/
│       │   └── main.yml                      # Default variables
│       ├── library/
│       │   └── stig_parser.py                # XCCDF parser module
│       ├── tasks/
│       │   └── main.yml                      # Main evaluation tasks
│       ├── templates/
│       │   └── cklb_template.xml.j2         # CKLB output template
│       ├── meta/
│       │   └── main.yml                      # Role metadata
│       └── README.md                          # Role documentation
├── evaluate_stig.yml                          # Main evaluation playbook
└── README.md                                  # This file
```

## Evaluation Results

The role automatically evaluates vulnerabilities and generates results. Status values:

- **NotReviewed**: Vulnerability has no automated check available
- **Open**: Vulnerability exists (finding)
- **NotAFinding**: Vulnerability does not exist (compliant)
- **NotApplicable**: Vulnerability does not apply to this system

## Role Variables

See `roles/palo_alto_stig_eval/defaults/main.yml` and `roles/palo_alto_stig_eval/README.md` for detailed variable documentation.

Key variables:
- `stig_xccdf_file`: Path to STIG XCCDF XML file
- `stig_asset_hostname`: Hostname of the asset being evaluated (used for output filename)
- `palo_alto_ip`: IP address or hostname of Palo Alto device
- `palo_alto_username`: Username for API authentication
- `palo_alto_password`: Password for API authentication (or use `palo_alto_api_key`)

## Usage Examples

### Basic Evaluation

```bash
ansible-playbook evaluate_stig.yml \
  -e "stig_asset_hostname=firewall01.example.com" \
  -e "stig_asset_ip=192.168.1.1"
```

### With Pre-populated Results

```bash
ansible-playbook evaluate_stig.yml \
  -e "stig_asset_hostname=firewall01.example.com" \
  -e "@evaluation_results.yml"
```

Where `evaluation_results.yml` contains:

```yaml
stig_evaluation_results:
  V-228639:
    status: "NotAFinding"
    comments: "Verified"
```

### Output File Naming

The CKLB file is automatically named using the format: `{hostname}_PAN-NDM-STIG-V3R3.cklb`

For example, if `stig_asset_hostname` is `firewall01.example.com`, the output file will be:
`firewall01-example-com_PAN-NDM-STIG-V3R3.cklb`

The file is saved in the playbook directory.

## CKLB Output Format

The generated CKLB file follows the standard DISA STIG Viewer checklist format and includes:

- Asset information (hostname, IP, MAC, etc.)
- STIG metadata (version, title, release info)
- All vulnerabilities with their evaluation status
- Comments and finding details for each vulnerability

The CKLB file can be imported directly into STIG Viewer for further analysis and reporting.

## Contributing

Contributions are welcome! Please ensure that:

1. Code follows Ansible best practices
2. XML parsing handles edge cases properly
3. CKLB output format matches STIG Viewer requirements

## License

See LICENSE file in the repository root.

## References

- [DISA STIG Viewer](https://public.cyber.mil/stigs/stig-viewing-tools/)
- [XCCDF Specification](https://csrc.nist.gov/publications/detail/sp/800-126/rev-3/final)
- [Palo Alto Networks Documentation](https://docs.paloaltonetworks.com/)
