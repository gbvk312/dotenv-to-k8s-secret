# Dotenv to Kubernetes Secret Converter

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)

A simple, zero-dependency Python CLI tool that converts local `.env` files into formatted Kubernetes `Secret` YAML manifests.

## Features
- **Zero Dependencies**: Pure Python, using standard libraries.
- **Base64 Encoding**: Automatically encodes your environment variable values in base64 as required by Kubernetes Secrets.
- **Quote Stripping**: Safely handles `.env` values wrapped in single or double quotes.

## Installation
1. Clone the repository:
   ```bash
   git clone https://github.com/gbvk312/dotenv-to-k8s-secret.git
   ```
2. Navigate to the project directory:
   ```bash
   cd dotenv-to-k8s-secret
   ```
3. Make the script executable:
   ```bash
   chmod +x dotenv_to_k8s.py
   ```

## Usage
Basic usage prints the YAML to `stdout`:
```bash
./dotenv_to_k8s.py .env --name my-app-secret
```

Specify a namespace:
```bash
./dotenv_to_k8s.py .env --name my-app-secret --namespace production
```

Output directly to a file:
```bash
./dotenv_to_k8s.py .env --name my-app-secret -o secret.yaml
```

You can then apply the generated manifest to your cluster:
```bash
kubectl apply -f secret.yaml
```
