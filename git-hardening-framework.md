# Git Repository Hardening Framework

A best practice systematic approach to preparing repositories for public/private GitHub publication and protecting confidential content.

---

## Quick Start Checklist

```
[ ] 1. Audit existing .gitignore (or create new)
[ ] 2. Walk directory tree - identify confidential content
[ ] 3. Update .gitignore with proper paths
[ ] 4. Set up .git/info/exclude for local-only rules
[ ] 5. Verify with git add --dry-run
[ ] 6. Audit README and public docs for sensitive references
[ ] 7. Final verification scan
[ ] 8. Initialize/reinitialize git if needed
```

---

## Step 1: Directory Classification

Walk every directory and classify:

| Classification | Action | Examples |
|----------------|--------|----------|
| **CONFIDENTIAL** | Must ignore | Customer data, internal docs, credentials |
| **INTERNAL** | Should ignore | Personal notes, daily tasks, feedback |
| **SENSITIVE** | Review needed | Config files, scripts with internal refs |
| **PUBLIC** | Safe to commit | Documentation, code, learning materials |

### Common Confidential Patterns

```
# Customer/Client Data
Customer-Work/
client-data/
accounts/
[CustomerName]/

# Internal Company Content
internal/
private/
confidential/

# Personal/HR
Personal/
Feedback/
performance/
career/

# Daily Operations
Daily-Tasks/
tasks/
agenda/
notes/

# Internal Processes
guidelines/       # If contains internal procedures
templates/        # If contains internal templates
compliance/       # If contains internal review processes
```

---

## Step 2: .gitignore Template

```gitignore
# ===========================================
# Repository .gitignore
# Security-hardened for public publication
# ===========================================

# -------------------------------------------
# CONFIDENTIAL - Customer & Internal Data
# -------------------------------------------

# Customer-specific work (NEVER commit)
Customer-Work/
client-data/
accounts/

# Internal documentation
docs/internal/
internal/

# Personal and HR content
Personal/
Feedback/
performance/

# Daily operations
Daily-Tasks/
tasks/
agenda/

# Internal processes (customize per project)
# guidelines/
# templates/
# compliance/

# -------------------------------------------
# SCRIPTS WITH INTERNAL REFERENCES
# -------------------------------------------

scripts/
# Or be selective:
# scripts/internal-*.sh
# scripts/*-internal.*

# -------------------------------------------
# ENVIRONMENT & DEPENDENCIES
# -------------------------------------------

# Python
venv/
.venv/
env/
__pycache__/
*.py[cod]
*.egg-info/

# Node
node_modules/
.pnpm-store/

# -------------------------------------------
# BUILD & OUTPUT
# -------------------------------------------

dist/
build/
out/
generated-*/
*.generated.*

# -------------------------------------------
# SECRETS & CREDENTIALS
# -------------------------------------------

# Environment files
.env
.env.*
!.env.example
*.env

# AWS
.aws/
aws-exports.js
**/amplify-meta.json

# Keys and certs
*.pem
*.key
*.cert
*.p12

# Secret files
secrets.json
credentials.json
**/deployment.json

# -------------------------------------------
# IDE & OS
# -------------------------------------------

.vscode/
.idea/
.DS_Store
Thumbs.db
desktop.ini

# -------------------------------------------
# TEMPORARY
# -------------------------------------------

*.tmp
*.temp
*.swp
*.bak
*.log
logs/
```

---

## Step 3: Local-Only Excludes

For rules you don't want in the repo at all, use `.git/info/exclude`:

```bash
# Create after git init
cat > .git/info/exclude << 'EOF'
# Local excludes (not shared with repo)

# Keep .gitignore private
.gitignore

# Local development files
local-notes.md
scratch/
EOF
```

---

## Step 4: Verification Commands

### Check what will be staged
```bash
git add --dry-run . 2>&1 | head -50
```

### Count files to be committed
```bash
git add --dry-run . 2>&1 | wc -l
```

### Scan for confidential directories
```bash
git add --dry-run . 2>&1 | grep -E "(Customer|internal|Personal|secret|credential)"
```

### Scan for sensitive file patterns
```bash
git add --dry-run . 2>&1 | grep -iE "(\.env|\.pem|\.key|secret|password|credential)"
```

### Full verification script
```bash
#!/bin/bash
echo "=== FILES TO BE COMMITTED ==="
git add --dry-run . 2>&1 | wc -l
echo ""
echo "=== CHECKING CONFIDENTIAL DIRS ==="
git add --dry-run . 2>&1 | grep -E "(Customer|internal|Personal|Feedback|Daily)" || echo "✅ None found"
echo ""
echo "=== CHECKING SENSITIVE PATTERNS ==="
git add --dry-run . 2>&1 | grep -iE "(secret|credential|password|\.env|\.pem|\.key)" || echo "✅ None found"
```

---

## Step 5: README Audit

Check public documentation for:

- [ ] Customer/client names
- [ ] Internal project codenames
- [ ] Account IDs or identifiers
- [ ] Internal URLs or endpoints
- [ ] Employee names (other than yourself)
- [ ] References to directories that won't be public

### Common README Fixes

| Before | After |
|--------|-------|
| "CustomerA, CustomerB, CustomerC" | "customer engagements" |
| "The `Customer-Work` folder contains..." | Remove or genericize |
| "Internal wiki at wiki.company.com" | Remove |
| "Account 123456789012" | Remove or use placeholder |

---

## Step 6: Fresh Start Protocol

If repo has problematic git history:

```bash
# Remove old git
rm -rf .git

# Initialize fresh
git init

# Verify .gitignore is working
git add --dry-run .

# Stage and commit
git add .
git commit -m "Initial commit"
```

---

## Step 7: Pre-Push Checklist

Before pushing to GitHub:

```
[ ] git add --dry-run shows only safe files
[ ] No customer names in any staged files
[ ] No internal URLs or endpoints
[ ] No credentials or secrets
[ ] No account IDs
[ ] README references only public content
[ ] .gitignore covers all confidential directories
[ ] Verified with grep scans
```

---

## Common Mistakes

1. **Windows paths in .gitignore** - Use forward slashes: `Blog/guidelines/` not `Blog\guidelines\`

2. **Including repo name in paths** - Paths are relative to repo root: `docs/internal/` not `RepoName/docs/internal/`

3. **Forgetting nested content** - `internal/` ignores top-level only. Use `**/internal/` for all levels.

4. **Ignoring .gitignore itself** - Can't be done in .gitignore. Use `.git/info/exclude`.

5. **Committed before ignoring** - Files already tracked aren't affected by .gitignore. Remove from index first:
   ```bash
   git rm -r --cached path/to/directory
   ```

---

## Directory-Specific Patterns

### AWS/Cloud Projects
```gitignore
.aws/
aws-exports.js
amplify/
cdk.out/
.terraform/
*.tfstate*
samconfig.toml
```

### Blog/Content Projects
```gitignore
drafts/private/
guidelines/
templates/
compliance/
```

### Customer/Client Work
```gitignore
Customer-Work/
accounts/
engagements/
internal/
```

### Development Projects
```gitignore
.env*
config/local.json
secrets/
credentials/
```

---

## Automation Script

Save as `harden-repo.sh`:

```bash
#!/bin/bash
set -e

echo "=== Git Repository Hardening ==="
echo ""

# Check if git initialized
if [ ! -d ".git" ]; then
    echo "⚠️  No .git directory. Initialize with: git init"
    exit 1
fi

# Check for .gitignore
if [ ! -f ".gitignore" ]; then
    echo "⚠️  No .gitignore found. Create one first."
    exit 1
fi

echo "📁 Files that would be staged:"
COUNT=$(git add --dry-run . 2>&1 | wc -l)
echo "   Total: $COUNT files"
echo ""

echo "🔍 Scanning for confidential patterns..."
CONFIDENTIAL=$(git add --dry-run . 2>&1 | grep -iE "(customer|internal|personal|feedback|secret|credential|password|\.env|\.pem|\.key)" || true)

if [ -n "$CONFIDENTIAL" ]; then
    echo "⚠️  POTENTIAL ISSUES FOUND:"
    echo "$CONFIDENTIAL"
    echo ""
    echo "Review these files before committing."
    exit 1
else
    echo "✅ No confidential patterns detected"
fi

echo ""
echo "✅ Repository appears hardened. Ready for: git add . && git commit"
```

---

*Framework Version: 1.0*
*Created: December 2025*
