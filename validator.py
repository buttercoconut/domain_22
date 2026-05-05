import os
import sys
import traceback

# Define required files and directories
REQUIRED = {
    "backend": [
        "app/main.py",
        "app/api/network_device.py",
        "app/api/monitoring.py",
        "app/models/network_device.py",
        "app/services/network_device_service.py",
        "requirements.txt",
    ],
    "frontend": [
        "package.json",
        "src/App.vue",
        "src/components/NetworkDeviceList.vue",
        "src/main.js",
    ],
}

BASE = os.path.dirname(os.path.abspath(__file__))

errors = []

for folder, files in REQUIRED.items():
    folder_path = os.path.join(BASE, folder)
    if not os.path.isdir(folder_path):
        errors.append(f"Missing directory: {folder_path}")
        continue
    for f in files:
        path = os.path.join(folder_path, f)
        if not os.path.isfile(path):
            errors.append(f"Missing file: {path}")
        else:
            # For Python files, try to compile to catch syntax errors
            if path.endswith('.py'):
                try:
                    with open(path, 'r', encoding='utf-8') as fh:
                        source = fh.read()
                    compile(source, path, 'exec')
                except Exception as e:
                    errors.append(f"Syntax error in {path}: {e}")

# Simple check for Vue files: ensure they contain <template> tag
for folder, files in REQUIRED.items():
    for f in files:
        if f.endswith('.vue'):
            path = os.path.join(BASE, folder, f)
            try:
                with open(path, 'r', encoding='utf-8') as fh:
                    content = fh.read()
                if '<template>' not in content:
                    errors.append(f"Missing <template> tag in {path}")
            except Exception as e:
                errors.append(f"Error reading {path}: {e}")

if errors:
    print("Validation failed:")
    for err in errors:
        print("-", err)
    sys.exit(1)
else:
    print("All files validated successfully.")
