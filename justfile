# Per-repo configuration
sdk_name := "runn-typescript-sdk"
spec_file := "runn.json"
# Runn's own download, listed at https://developer.runn.io/openapi
spec_url := "https://developer.runn.io/openapi/v1.0.0.json"

# Show available commands
help:
    @just --list

# Install system dependencies (macOS)
install-jdk:
    brew install openjdk

# Remove build output
clean:
    rm -rf dist

# Download Runn's published spec into runn.json, keeping our method names (scripts/merge_spec.py)
fetch-spec:
    #!/usr/bin/env bash
    set -euo pipefail
    tmp=$(mktemp)
    trap 'rm -f "$tmp"' EXIT
    curl -fsSL -o "$tmp" "{{ spec_url }}"
    python3 scripts/merge_spec.py "$tmp" {{ spec_file }}

# Refresh from Runn: download, regenerate and compile
refresh: fetch-spec build

# Generate SDK from OpenAPI spec and compile TypeScript
build:
    #!/usr/bin/env bash
    set -euo pipefail
    if [ ! -f "{{ spec_file }}" ]; then
        echo "Error: {{ spec_file }} not found"
        exit 1
    fi
    echo "Generating {{ sdk_name }} from OpenAPI spec..."
    export PATH="/opt/homebrew/opt/openjdk/bin:$PATH"
    pnpm dlx @openapitools/openapi-generator-cli generate \
        -i {{ spec_file }} \
        -g typescript-axios \
        -o . \
        --additional-properties=npmName={{ sdk_name }},modelPropertyNaming=camelCase,useSingleRequestParameter=true,importFileExtension=.js
    # The generator never deletes docs for models that no longer exist.
    comm -23 <(ls docs | sed 's#^#docs/#' | sort) <(grep '^docs/' .openapi-generator/FILES | sort) | xargs rm -f
    echo "Compiling TypeScript..."
    pnpm run build

# Compile TypeScript only (no regeneration): dist/ (CommonJS) and dist/esm (ES modules)
compile:
    pnpm run build
