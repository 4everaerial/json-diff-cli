#!/usr/bin/env python3
"""
JSON Diff CLI - Micro-Tool for Developer Use
A fast, flexible CLI tool for comparing JSON files and data structures.
"""

import argparse
import json
import sys
from pathlib import Path
from typing import Dict, Any, List, Optional
import difflib
import yaml
from datetime import datetime


class JSONDiff:
    """Core JSON diffing functionality"""
    
    def __init__(self, 
                 format: str = 'unified',
                 context_lines: int = 3,
                 ignore_order: bool = False,
                 ignore_whitespace: bool = False):
        self.format = format
        self.context_lines = context_lines
        self.ignore_order = ignore_order
        self.ignore_whitespace = ignore_whitespace
    
    def compare_files(self, file1: str, file2: str) -> Dict[str, Any]:
        """Compare two JSON files"""
        try:
            with open(file1, 'r', encoding='utf-8') as f1, \
                 open(file2, 'r', encoding='utf-8') as f2:
                data1 = json.load(f1)
                data2 = json.load(f2)
                return self._compare_data(data1, data2, file1, file2)
        except FileNotFoundError as e:
            return {"error": str(e)}
        except json.JSONDecodeError as e:
            return {"error": f"Invalid JSON: {e}"}
    
    def compare_strings(self, json1: str, json2: str, label1: str = "input1", label2: str = "input2") -> Dict[str, Any]:
        """Compare two JSON strings"""
        try:
            data1 = json.loads(json1)
            data2 = json.loads(json2)
            return self._compare_data(data1, data2, label1, label2)
        except json.JSONDecodeError as e:
            return {"error": f"Invalid JSON: {e}"}
    
    def _compare_data(self, data1: Any, data2: Any, label1: str, label2: str) -> Dict[str, Any]:
        """Core data comparison logic"""
        diff_info = {
            "timestamp": datetime.now().isoformat(),
            "files": [label1, label2],
            "summary": {}
        }
        
        # Check equality
        if data1 == data2:
            diff_info["summary"]["status"] = "identical"
            diff_info["summary"]["differences"] = 0
            return diff_info
        
        diff_info["summary"]["status"] = "different"
        
        # Detailed comparison based on format
        if self.format == 'unified':
            diff_info["diff"] = self._unified_diff(data1, data2)
        elif self.format == 'summary':
            diff_info["diff"] = self._summary_diff(data1, data2)
        else:
            diff_info["diff"] = self._structured_diff(data1, data2)
        
        # Count differences
        diff_info["summary"]["differences"] = self._count_differences(diff_info["diff"])
        
        return diff_info
    
    def _unified_diff(self, data1: Any, data2: Any) -> str:
        """Generate unified diff format"""
        str1 = json.dumps(data1, indent=2, sort_keys=self.ignore_order)
        str2 = json.dumps(data2, indent=2, sort_keys=self.ignore_order)
        
        diff = difflib.unified_diff(
            str1.splitlines(keepends=True),
            str2.splitlines(keepends=True),
            fromfile="original",
            tofile="modified"
        )
        return ''.join(diff)
    
    def _summary_diff(self, data1: Any, data2: Any) -> Dict[str, Any]:
        """Generate summary of differences"""
        return {
            "type_mismatches": self._find_type_differences(data1, data2),
            "missing_keys": self._find_missing_keys(data1, data2),
            "added_keys": self._find_missing_keys(data2, data1)
        }
    
    def _structured_diff(self, data1: Any, data2: Any) -> Dict[str, Any]:
        """Generate structured diff output"""
        return {
            "original": data1,
            "modified": data2,
            "differences": self._recursive_diff(data1, data2)
        }
    
    def _find_type_differences(self, data1: Any, data2: Any) -> List[str]:
        """Find type mismatches"""
        differences = []
        if type(data1) != type(data2):
            differences.append(f"Type mismatch: {type(data1).__name__} vs {type(data2).__name__}")
        return differences
    
    def _find_missing_keys(self, dict1: Dict, dict2: Dict) -> List[str]:
        """Find keys present in dict1 but missing from dict2"""
        return [key for key in dict1 if key not in dict2]
    
    def _recursive_diff(self, data1: Any, data2: Any) -> Any:
        """Recursive diff implementation"""
        if data1 == data2:
            return None
        
        if type(data1) != type(data2):
            return {"type_change": {"from": type(data1).__name__, "to": type(data2).__name__}}
        
        if isinstance(data1, dict):
            diff = {}
            all_keys = set(data1.keys()) | set(data2.keys())
            for key in all_keys:
                if key in data1 and key in data2:
                    nested_diff = self._recursive_diff(data1[key], data2[key])
                    if nested_diff is not None:
                        diff[key] = nested_diff
                elif key in data1:
                    diff[key] = {"removed": data1[key]}
                else:
                    diff[key] = {"added": data2[key]}
            return diff if diff else None
        
        elif isinstance(data1, list):
            if self.ignore_order:
                # Set comparison for unordered lists
                set1 = set(str(item) for item in data1)
                set2 = set(str(item) for item in data2)
                return {
                    "removed": list(set1 - set2),
                    "added": list(set2 - set1)
                }
            else:
                # Line-based comparison for ordered lists
                return {"line_diff": list(zip(data1, data2))}
        
        else:
            # Primitive values
            return {"old": data1, "new": data2}
    
    def _count_differences(self, diff: Any) -> int:
        """Count differences in diff output"""
        if isinstance(diff, dict):
            return sum(self._count_differences(v) for v in diff.values())
        elif isinstance(diff, list):
            return sum(self._count_differences(item) for item in diff)
        elif diff is not None:
            return 1
        return 0


def main():
    """CLI entry point"""
    parser = argparse.ArgumentParser(
        description="JSON Diff CLI - Compare JSON files and data structures",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  json-diff file1.json file2.json
  json-diff --format summary file1.json file2.json
  json-diff --ignore-order --context 5 file1.json file2.json
  echo '{"a": 1}' | json-diff --stdin file2.json
        """
    )
    
    parser.add_argument('file1', help='First JSON file or "-" for stdin')
    parser.add_argument('file2', help='Second JSON file')
    parser.add_argument('--format', choices=['unified', 'summary', 'structured'], 
                       default='unified', help='Output format')
    parser.add_argument('--context', type=int, default=3, 
                       help='Number of context lines for unified diff')
    parser.add_argument('--ignore-order', action='store_true', 
                       help='Ignore array ordering differences')
    parser.add_argument('--ignore-whitespace', action='store_true', 
                       help='Ignore whitespace differences')
    parser.add_argument('--output', '-o', help='Output file (default: stdout)')
    parser.add_argument('--quiet', '-q', action='store_true', 
                       help='Suppress output, return exit code only')
    parser.add_argument('--version', action='version', version='JSON Diff CLI 1.0.0')
    
    args = parser.parse_args()
    
    # Initialize diff engine
    diff_engine = JSONDiff(
        format=args.format,
        context_lines=args.context,
        ignore_order=args.ignore_order,
        ignore_whitespace=args.ignore_whitespace
    )
    
    # Handle stdin for first file
    if args.file1 == '-':
        json1 = sys.stdin.read()
    else:
        json1 = args.file1
    
    # Compare
    if json1.startswith('{') and ' ' in json1:
        # Likely string input
        result = diff_engine.compare_strings(json1, open(args.file2).read(), "stdin", args.file2)
    else:
        # File comparison
        result = diff_engine.compare_files(args.file1, args.file2)
    
    # Output result
    if args.output:
        with open(args.output, 'w') as f:
            json.dump(result, f, indent=2)
    elif not args.quiet:
        print(json.dumps(result, indent=2))
    
    # Exit code
    if "error" in result:
        sys.exit(1)
    elif result.get("summary", {}).get("status") == "identical":
        sys.exit(0)
    else:
        sys.exit(2)


if __name__ == "__main__":
    main()