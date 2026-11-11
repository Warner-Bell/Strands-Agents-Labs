# Python Virtual Environment Commands

> **⚠️ IMPORTANT**: Commands may vary depending on your Python version, pip version, and operating system. The commands below represent the most common setups. If a command doesn't work in your environment, try the alternative versions provided or consult your system-specific documentation.

Quick reference for managing Python virtual environments in the Strands-Agents project.

## Create Virtual Environment

```bash
# Most common (try first)
python -m venv venv

# Alternative for systems with both Python 2 and 3
python3 -m venv venv

# Create with specific name
python -m venv my_env

# Create in custom directory
python -m venv /path/to/custom/venv
```

## Activate Virtual Environment

```bash
# Linux/macOS/WSL
source venv/bin/activate

# Windows Command Prompt
venv\Scripts\activate

# Windows PowerShell
venv\Scripts\Activate.ps1

# Git Bash (Windows)
source venv/Scripts/activate
```

## Deactivate Virtual Environment

```bash
# All platforms (when activated)
deactivate
```

## Show Current Environment Info

```bash
# Check Python location and version
which python    # or: which python3
python --version    # or: python3 --version

# Check pip version
pip --version    # or: pip3 --version

# Check if virtual environment is active
echo $VIRTUAL_ENV    # Linux/macOS/WSL
echo %VIRTUAL_ENV%   # Windows Command Prompt

# List installed packages
pip list
```

## Find Existing Virtual Environments

```bash
# Find all virtual environments (most reliable)
find . -name "pyvenv.cfg" -type f 2>/dev/null

# Find common venv directory names
find . -maxdepth 3 -type d \( -name "venv" -o -name ".venv" -o -name "env" -o -name "virtualenv" \) 2>/dev/null

# Windows PowerShell alternative
Get-ChildItem -Recurse -Name "pyvenv.cfg" -ErrorAction SilentlyContinue
```

## Install Dependencies

```bash
# Install core Strands-Agents dependencies
pip install strands-agents strands-agents-tools

# Install from requirements file
pip install -r requirements.txt

# Install specific provider extras
pip install strands-agents[litellm]  # OpenAI, Azure, Anthropic
pip install strands-agents[ollama]   # Local Ollama models

# Install AWS dependencies
pip install boto3
```

## Manage Dependencies

```bash
# Generate requirements file
pip freeze > requirements.txt

# Install exact versions from requirements
pip install -r requirements.txt

# Upgrade packages
pip install --upgrade strands-agents
pip install --upgrade -r requirements.txt

# Uninstall packages
pip uninstall strands-agents
```

## Remove Virtual Environment

```bash
# Deactivate first
deactivate

# Remove directory
rm -rf venv                           # Linux/macOS/WSL
rmdir /s venv                         # Windows Command Prompt
Remove-Item -Recurse -Force venv      # Windows PowerShell
```

## Project-Specific Setup

```bash
# Complete Strands-Agents setup
python -m venv venv                   # or: python3 -m venv venv
source venv/bin/activate              # or Windows equivalent
pip install strands-agents strands-agents-tools
pip install boto3  # for AWS Bedrock templates

# For lab exercises
cd labs/lab-01-getting-started
pip install -r requirements.txt

# For templates
cd templates/aws-bedrock-agent
pip install -r requirements.txt
```

## Troubleshooting

```bash
# Check if virtual environment is active
echo $VIRTUAL_ENV    # Should show path if active

# Verify Python location
which python    # or: which python3

# Common fixes
chmod +x venv/bin/activate    # Linux/macOS permission fix

# Recreate corrupted environment
deactivate
rm -rf venv    # or Windows equivalent
python -m venv venv
source venv/bin/activate    # or Windows equivalent
pip install -r requirements.txt
```

## Environment-Specific Notes

### **Windows**
- Use `python` command (usually)
- Activation: `venv\Scripts\activate`
- Path separators: `\`

### **Linux/macOS**
- May need `python3` command
- Activation: `source venv/bin/activate`
- Path separators: `/`

### **WSL (Windows Subsystem for Linux)**
- Use `python3` command
- Linux-style activation and paths
- Can access Windows files via `/mnt/c/`

### **Conda Users**
- May prefer: `conda create -n myenv python=3.10`
- Activation: `conda activate myenv`

## Best Practices

- Always activate virtual environment before installing packages
- Use `requirements.txt` to track dependencies
- Name virtual environment `venv` for consistency
- Add `venv/` to `.gitignore`
- Deactivate when switching projects
- Test commands in your specific environment first
