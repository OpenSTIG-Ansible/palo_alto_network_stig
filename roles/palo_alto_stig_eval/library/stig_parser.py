#!/usr/bin/env python3
"""
Ansible module to parse XCCDF STIG files and extract rule information
"""

import xml.etree.ElementTree as ET
import json
from ansible.module_utils.basic import AnsibleModule

# XCCDF namespace
XCCDF_NS = 'http://checklists.nist.gov/xccdf/1.1'
DC_NS = 'http://purl.org/dc/elements/1.1'

def parse_stig_xccdf(xccdf_file):
    """Parse XCCDF file and extract all Groups/Rules"""
    try:
        tree = ET.parse(xccdf_file)
        root = tree.getroot()
        
        stig_info = {}
        groups = []
        
        # Extract STIG metadata
        title_elem = root.find('.//{http://checklists.nist.gov/xccdf/1.1}title')
        stig_info['title'] = title_elem.text if title_elem is not None and title_elem.text else ""
        
        version_elem = root.find('.//{http://checklists.nist.gov/xccdf/1.1}version')
        stig_info['version'] = version_elem.text if version_elem is not None and version_elem.text else ""
        
        release_info = root.find('.//{http://checklists.nist.gov/xccdf/1.1}plain-text[@id="release-info"]')
        stig_info['release_info'] = release_info.text if release_info is not None and release_info.text else ""
        
        # Extract all Groups
        for group in root.findall('.//{http://checklists.nist.gov/xccdf/1.1}Group'):
            group_id = group.get('id')
            if not group_id:
                continue
                
            group_data = {
                'id': group_id,
                'title': '',
                'description': '',
                'rules': []
            }
            
            title_elem = group.find('{http://checklists.nist.gov/xccdf/1.1}title')
            if title_elem is not None and title_elem.text:
                group_data['title'] = title_elem.text
            
            desc_elem = group.find('{http://checklists.nist.gov/xccdf/1.1}description')
            if desc_elem is not None and desc_elem.text:
                group_data['description'] = desc_elem.text
            
            # Extract Rules within Group
            for rule in group.findall('.//{http://checklists.nist.gov/xccdf/1.1}Rule'):
                rule_id = rule.get('id')
                if not rule_id:
                    continue
                
                rule_data = {
                    'id': rule_id,
                    'version': '',
                    'title': '',
                    'description': '',
                    'severity': rule.get('severity', ''),
                    'weight': rule.get('weight', ''),
                    'check_content': '',
                    'fixtext': '',
                    'identifiers': {}
                }
                
                version_elem = rule.find('{http://checklists.nist.gov/xccdf/1.1}version')
                if version_elem is not None and version_elem.text:
                    rule_data['version'] = version_elem.text
                
                title_elem = rule.find('{http://checklists.nist.gov/xccdf/1.1}title')
                if title_elem is not None and title_elem.text:
                    rule_data['title'] = title_elem.text
                
                desc_elem = rule.find('{http://checklists.nist.gov/xccdf/1.1}description')
                if desc_elem is not None and desc_elem.text:
                    rule_data['description'] = desc_elem.text
                
                # Extract check content
                check_elem = rule.find('.//{http://checklists.nist.gov/xccdf/1.1}check-content')
                if check_elem is not None and check_elem.text:
                    rule_data['check_content'] = check_elem.text
                
                # Extract fix text
                fixtext_elem = rule.find('{http://checklists.nist.gov/xccdf/1.1}fixtext')
                if fixtext_elem is not None and fixtext_elem.text:
                    rule_data['fixtext'] = fixtext_elem.text
                
                # Extract identifiers
                for ident in rule.findall('.//{http://checklists.nist.gov/xccdf/1.1}ident'):
                    system = ident.get('system', '')
                    value = ident.text if ident.text else ''
                    if system:
                        rule_data['identifiers'][system] = value
                
                group_data['rules'].append(rule_data)
            
            groups.append(group_data)
        
        return {
            'stig_info': stig_info,
            'groups': groups
        }
        
    except Exception as e:
        return {'error': str(e)}

def main():
    module = AnsibleModule(
        argument_spec=dict(
            xccdf_file=dict(type='str', required=True),
        ),
        supports_check_mode=True
    )
    
    xccdf_file = module.params['xccdf_file']
    
    try:
        result = parse_stig_xccdf(xccdf_file)
        
        if 'error' in result:
            module.fail_json(msg=f"Error parsing STIG file: {result['error']}")
        
        module.exit_json(changed=False, **result)
        
    except Exception as e:
        module.fail_json(msg=f"Unexpected error: {str(e)}")

if __name__ == '__main__':
    main()

