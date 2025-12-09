# Automated STIG Checks

This document describes the automated STIG checks implemented in the Palo Alto STIG evaluation role.

## Overview

The role now includes automated checks that connect to Palo Alto firewalls via the REST API and evaluate configuration against STIG requirements. Checks are executed automatically and results are populated in the evaluation results.

## Supported Automated Checks

The following STIG vulnerabilities have automated checks implemented:

| Vulnerability ID | Check Description | Status |
|-----------------|-------------------|--------|
| V-228639 | Authentication profile failed attempts set to 3 | ✅ |
| V-228640 | Login banner configured with DoD text | ✅ |
| V-228642 | System log syslog profile for all severity levels | ✅ |
| V-228643 | Hostname configured and syslog hostname setting | ✅ |
| V-228645 | Management services - HTTP/Telnet disabled | ✅ |
| V-228647 | FIPS mode enabled (for RADIUS) | ✅ |
| V-228648 | Password complexity - minimum length 15 | ✅ |
| V-228650 | Password complexity - minimum uppercase 1 | ✅ |
| V-228651 | Password complexity - minimum lowercase 1 | ✅ |
| V-228652 | Password complexity - minimum numeric 1 | ✅ |
| V-228653 | Password complexity - minimum special 1 | ✅ |
| V-228654 | Password complexity - differs by 8 characters | ✅ |
| V-228655 | Management services - HTTP/Telnet disabled | ✅ |
| V-228658 | Idle timeout <= 10 minutes | ✅ |
| V-228670 | SNMP version 3 | ✅ |

## How It Works

1. **Collection Modules**: Uses the official `paloaltonetworks.panos` Ansible collection
2. **Configuration Retrieval**: Uses `panos_config` module to query device configuration via XPath
3. **Operational Commands**: Uses `panos_op` module for operational commands (e.g., FIPS mode check)
4. **XML Parsing**: Parses returned XML configuration using Ansible's xpath filter
5. **Evaluation**: Compares configuration values against STIG requirements
6. **Result Update**: Evaluation results are automatically updated with status and comments

## Usage

### Basic Usage

```bash
ansible-playbook evaluate_stig.yml \
  -e "palo_alto_ip=192.168.1.1" \
  -e "palo_alto_username=admin" \
  -e "palo_alto_password=your_password"
```

### With API Key

```bash
ansible-playbook evaluate_stig.yml \
  -e "palo_alto_ip=192.168.1.1" \
  -e "palo_alto_api_key=your_api_key"
```

### Disable Automated Checks

To run in manual evaluation mode only:

```bash
ansible-playbook evaluate_stig.yml \
  -e "stig_run_automated_checks=false"
```

## Requirements

- Palo Alto Networks Ansible collection (`paloaltonetworks.panos`) must be installed
- Palo Alto firewall must have REST API enabled
- User account must have appropriate permissions to read configuration
- Network connectivity to the firewall management interface
- SSL certificate validation can be disabled with `palo_alto_validate_certs: false`

Install the collection:
```bash
ansible-galaxy collection install paloaltonetworks.panos
```

## Adding New Checks

To add a new automated check:

1. Add a `panos_config` or `panos_op` task to `roles/palo_alto_stig_eval/tasks/automated_checks.yml`
2. Add an evaluation task that parses the XML response and sets a fact with the check result
3. Add the result to the `automated_check_results` fact collection
4. The check result should have:
   ```yaml
   check_v_XXXXX:
     status: 'NotAFinding' | 'Open' | 'NotReviewed' | 'NotApplicable'
     message: 'Description of check result'
   ```

## Limitations

- Some checks require manual review (e.g., verifying DoD banner text matches exactly)
- Device-specific configurations may require custom checks
- API access must be available and properly configured
- Some checks may require Panorama vs. standalone firewall considerations

## Troubleshooting

### API Connection Issues

- Verify network connectivity to the firewall
- Check API key or credentials are correct
- Ensure REST API is enabled on the firewall
- Review firewall logs for API access attempts

### Check Failures

- Review the check function implementation
- Verify XPath queries match your PAN-OS version
- Check that required configuration paths exist
- Review error messages in playbook output

## Future Enhancements

- Additional automated checks for remaining vulnerabilities
- Support for Panorama-managed firewalls
- Batch checking of multiple firewalls
- Custom check plugins for organization-specific requirements

