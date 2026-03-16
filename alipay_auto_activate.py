#!/usr/bin/env python3
"""
alipay-auto-activate - Alipay payment automatic activation tool for OpenClaw Skills
No server required, uses GitHub Gist to store activation codes

Author: HansXu-1986
License: MIT
"""

import json
import requests
from typing import List, Dict, Tuple, Optional

GITHUB_API_URL = "https://api.github.com/gists"


class AlipayAutoActivate:
    def __init__(self, github_token: str, gist_id: str):
        self.github_token = github_token
        self.gist_id = gist_id
        self.headers = {
            "Authorization": f"token {github_token}",
            "Accept": "application/vnd.github.v3+json"
        }

    def get_activated_codes(self) -> Tuple[List[str], Optional[str]]:
        """Get current list of activated codes from Gist"""
        try:
            url = f"{GITHUB_API_URL}/{self.gist_id}"
            resp = requests.get(url, headers=self.headers, timeout=10)
            resp.raise_for_status()
            data = resp.json()
            
            # Get the file content
            files = data.get("files", {})
            if not files:
                return [], "No files found in Gist"
            
            # Find activated-codes.json
            for filename, file_info in files.items():
                if "activated-codes" in filename:
                    content = file_info.get("content", "")
                    try:
                        json_data = json.loads(content)
                        codes = json_data.get("activated_codes", [])
                        return codes, None
                    except json.JSONDecodeError as e:
                        return [], f"JSON decode error: {e}"
            
            return [], "activated-codes.json not found in Gist"
        
        except Exception as e:
            return [], f"Error fetching Gist: {e}"

    def add_activation_code(self, code: str) -> Tuple[bool, str]:
        """Add a new activation code to Gist"""
        try:
            # Get current codes
            codes, error = self.get_activated_codes()
            if error:
                # If error, start with empty list
                codes = []
            
            # Check if already exists
            if code in codes:
                return True, f"Activation code {code} already exists"
            
            # Add new code
            codes.append(code)
            
            # Update Gist
            update_url = f"{GITHUB_API_URL}/{self.gist_id}"
            data = {
                "files": {
                    "activated-codes.json": {
                        "content": json.dumps({
                            "activated_codes": codes
                        }, indent=2)
                    }
                }
            }
            
            resp = requests.patch(update_url, headers=self.headers, json=data, timeout=10)
            resp.raise_for_status()
            
            return True, f"Successfully added activation code: {code}, total: {len(codes)}"
        
        except Exception as e:
            return False, f"Error adding activation code: {e}"

    def delete_activation_code(self, code: str) -> Tuple[bool, str]:
        """Delete an activation code from Gist"""
        try:
            codes, error = self.get_activated_codes()
            if error:
                return False, error
            
            if code not in codes:
                return False, f"Activation code {code} not found"
            
            codes.remove(code)
            
            # Update Gist
            update_url = f"{GITHUB_API_URL}/{self.gist_id}"
            data = {
                "files": {
                    "activated-codes.json": {
                        "content": json.dumps({
                            "activated_codes": codes
                        }, indent=2)
                    }
                }
            }
            
            resp = requests.patch(update_url, headers=self.headers, json=data, timeout=10)
            resp.raise_for_status()
            
            return True, f"Successfully deleted activation code: {code}, remaining: {len(codes)}"
        
        except Exception as e:
            return False, f"Error deleting activation code: {e}"

    def verify_activation(self, code: str, activation_list_url: str) -> Tuple[bool, str]:
        """Verify if an activation code is valid (public version)"""
        try:
            if not code or code.strip() == "":
                return False, "No activation code provided"
            
            resp = requests.get(activation_list_url, timeout=10)
            resp.raise_for_status()
            data = resp.json()
            activated_codes = data.get("activated_codes", [])
            
            if code in activated_codes:
                return True, f"Activation code {code} is valid"
            else:
                return False, f"Activation code {code} not found"
        
        except Exception as e:
            return False, f"Verification error: {e}"


def format_activation_list(codes: List[str]) -> str:
    """Format activation list for display"""
    if not codes:
        return "📋 目前没有激活码"
    
    lines = [f"📋 已激活列表（共 {len(codes)} 个）:"]
    for i, code in enumerate(codes, 1):
        lines.append(f"{i}. {code}")
    
    return "\n".join(lines)
