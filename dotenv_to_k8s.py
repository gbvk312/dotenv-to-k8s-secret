#!/usr/bin/env python3
"""
Convert a .env file to a Kubernetes Secret manifest (YAML).
"""
import argparse
import base64
import sys
import os

def parse_env_file(filepath):
    """Parses a simple .env file into a dictionary."""
    env_vars = {}
    with open(filepath, 'r', encoding='utf-8') as f:
        for line in f:
            line = line.strip()
            # Ignore comments and empty lines
            if not line or line.startswith('#'):
                continue
            
            if '=' in line:
                key, val = line.split('=', 1)
                key = key.strip()
                val = val.strip()
                # Remove surrounding quotes if any
                if (val.startswith('"') and val.endswith('"')) or (val.startswith("'") and val.endswith("'")):
                    val = val[1:-1]
                env_vars[key] = val
    return env_vars

def generate_k8s_secret(name, namespace, data):
    """Generates Kubernetes Secret YAML string from a dictionary of env vars."""
    yaml_lines = [
        "apiVersion: v1",
        "kind: Secret",
        "metadata:",
        f"  name: {name}"
    ]
    if namespace:
        yaml_lines.append(f"  namespace: {namespace}")
        
    yaml_lines.append("type: Opaque")
    yaml_lines.append("data:")
    
    for k, v in data.items():
        encoded_val = base64.b64encode(v.encode('utf-8')).decode('utf-8')
        yaml_lines.append(f"  {k}: {encoded_val}")
        
    return '\n'.join(yaml_lines)

def main():
    parser = argparse.ArgumentParser(description="Convert .env files into Kubernetes Secret YAML.")
    parser.add_argument("env_file", help="Path to the .env file")
    parser.add_argument("-n", "--name", required=True, help="Name of the Kubernetes Secret")
    parser.add_argument("--namespace", help="Namespace for the Secret")
    parser.add_argument("-o", "--output", help="Output file path (default: stdout)")
    
    args = parser.parse_args()
    
    if not os.path.exists(args.env_file):
        print(f"Error: {args.env_file} does not exist.", file=sys.stderr)
        sys.exit(1)
        
    try:
        env_data = parse_env_file(args.env_file)
    except Exception as e:
        print(f"Failed to read {args.env_file}: {e}", file=sys.stderr)
        sys.exit(1)
        
    if not env_data:
        print("Warning: The provided .env file is empty or contains only comments.", file=sys.stderr)
        
    yaml_output = generate_k8s_secret(args.name, args.namespace, env_data)
    
    if args.output:
        try:
            with open(args.output, 'w', encoding='utf-8') as f:
                f.write(yaml_output + '\n')
            print(f"Secret written to {args.output}")
        except Exception as e:
            print(f"Failed to write to {args.output}: {e}", file=sys.stderr)
            sys.exit(1)
    else:
        print(yaml_output)

if __name__ == "__main__":
    main()
