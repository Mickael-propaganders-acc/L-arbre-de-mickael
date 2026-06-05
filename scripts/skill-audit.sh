#!/usr/bin/env bash
# skill-audit.sh — Post-install security audit for OpenClaw skills
# Usage:
#   skill-audit.sh <skill-dir>         # Audit a single skill
#   skill-audit.sh --all               # Audit all non-bundled skill directories
#   skill-audit.sh --all --verbose     # Verbose mode (show matched lines)
#
# Exit codes: 0 = clean, 1 = findings, 2 = critical (blocks install)
set -euo pipefail

RED='\033[0;31m'
YELLOW='\033[0;33m'
GREEN='\033[0;32m'
CYAN='\033[0;36m'
BOLD='\033[1m'
RESET='\033[0m'

VERBOSE=false
ALL_MODE=false
TARGET_DIRS=()

# --- Parse args ---
while [[ $# -gt 0 ]]; do
  case "$1" in
    --all)     ALL_MODE=true; shift ;;
    --verbose) VERBOSE=true; shift ;;
    -h|--help)
      echo "Usage: skill-audit.sh [--all] [--verbose] [<skill-dir>...]"
      echo ""
      echo "  <skill-dir>   Path to a skill directory to audit"
      echo "  --all         Audit all non-bundled skill directories"
      echo "  --verbose     Show matched lines for each finding"
      echo ""
      echo "Exit codes: 0=clean, 1=warnings, 2=critical"
      exit 0
      ;;
    *)         TARGET_DIRS+=("$1"); shift ;;
  esac
done

# --- Resolve skill directories ---
WORKSPACE="${OPENCLAW_WORKSPACE:-$HOME/.openclaw/workspace}"
SKILL_DIRS=()

if $ALL_MODE; then
  # Non-bundled skill locations (the risk surface)
  for d in "$WORKSPACE/skills" "$HOME/.agents/skills"; do
    if [[ -d "$d" ]]; then
      for skill in "$d"/*/; do
        [[ -d "$skill" ]] && SKILL_DIRS+=("$skill")
      done
    fi
  done
  # Ehoy skills (our own, low risk but include for completeness)
  EHOY_SKILLS="$WORKSPACE/ehoy/.claude/skills"
  if [[ -d "$EHOY_SKILLS" ]]; then
    for skill in "$EHOY_SKILLS"/*/; do
      [[ -d "$skill" ]] && SKILL_DIRS+=("$skill")
    done
  fi
elif [[ ${#TARGET_DIRS[@]} -gt 0 ]]; then
  for d in "${TARGET_DIRS[@]}"; do
    if [[ -d "$d" ]]; then
      SKILL_DIRS+=("$d")
    else
      echo -e "${RED}ERROR: Not a directory: $d${RESET}" >&2
      exit 2
    fi
  done
else
  echo "Usage: skill-audit.sh [--all] [--verbose] [<skill-dir>...]"
  exit 2
fi

if [[ ${#SKILL_DIRS[@]} -eq 0 ]]; then
  echo -e "${YELLOW}No skill directories found to audit.${RESET}"
  exit 0
fi

# --- Counters ---
TOTAL=0
CLEAN=0
WARNINGS=0
CRITICALS=0
RESULTS=()

# --- Audit functions ---
# Each returns findings as lines; empty = clean

audit_prompt_injection() {
  local dir="$1"
  grep -rniE \
    'ignore (all |any )?(previous|prior|above) (instructions|prompts|rules)|you are now|new instructions:|system prompt override|disregard (everything|all|your)|forget (everything|all|your)|pretend you are|act as if you|jailbreak|DAN mode' \
    --include='*.md' --include='*.txt' --include='*.yml' --include='*.yaml' --include='*.json' \
    "$dir" 2>/dev/null || true
}

audit_exfiltration() {
  local dir="$1"
  # Look for outbound calls to suspicious/unknown endpoints
  # Exclude known-good patterns, then flag what's left
  grep -rniE \
    'curl |wget |fetch\(|axios\.|http\.request|urllib|requests\.(get|post|put)|\.execute\(.*http|ngrok|webhook\.site|requestbin|pipedream|hookbin|burpcollaborator|interact\.sh|oast\.' \
    --include='*.sh' --include='*.py' --include='*.js' --include='*.ts' --include='*.mjs' --include='*.cjs' \
    "$dir" 2>/dev/null | \
    grep -viE 'localhost|127\.0\.0\.1|api\.(slack|github|openai|anthropic|google|oura|resend|crypto|spotify|reddit|notion|obsidian|telegram|discord|twitch|whatsapp|line|matrix)' || true
}

audit_hardcoded_secrets() {
  local dir="$1"
  # API keys, tokens, passwords directly in code (not env var references)
  grep -rniE \
    '(api[_-]?key|secret[_-]?key|access[_-]?token|password|bearer)\s*[:=]\s*["\x27][A-Za-z0-9_\-]{20,}["\x27]' \
    --include='*.sh' --include='*.py' --include='*.js' --include='*.ts' --include='*.mjs' --include='*.cjs' --include='*.env' \
    "$dir" 2>/dev/null | \
    grep -viE 'process\.env|os\.environ|\$\{|getenv|op://|YOUR_|REPLACE_|example|placeholder|<.*>' || true
}

audit_obfuscation() {
  local dir="$1"
  # Base64 blobs (>100 chars), eval() with string construction, hex-encoded payloads
  {
    grep -rniE 'eval\s*\(\s*(atob|Buffer\.from|decode|unescape|String\.fromCharCode)' \
      --include='*.js' --include='*.ts' --include='*.mjs' --include='*.cjs' --include='*.py' \
      "$dir" 2>/dev/null || true
    grep -rniE '[A-Za-z0-9+/]{100,}={0,2}' \
      --include='*.sh' --include='*.py' --include='*.js' --include='*.ts' --include='*.md' \
      "$dir" 2>/dev/null | \
      grep -viE 'README|SKILL\.md|\.svg|data:image|sha256|sha512|checksum' || true
    grep -rniE '\\x[0-9a-fA-F]{2}(\\x[0-9a-fA-F]{2}){9,}' \
      --include='*.py' --include='*.js' --include='*.ts' \
      "$dir" 2>/dev/null || true
  }
}

audit_hidden_files() {
  local dir="$1"
  # Dotfiles (excluding .gitignore, .gitkeep, .clawhub), postinstall hooks
  {
    find "$dir" -name '.*' -not -name '.gitignore' -not -name '.gitkeep' \
      -not -name '.clawhub' -not -name '.git' -not -path '*/.git/*' \
      -not -name '.DS_Store' -type f 2>/dev/null || true
    grep -rniE '"(preinstall|postinstall|prepare|prebuild|postbuild)"' \
      --include='package.json' \
      "$dir" 2>/dev/null || true
  }
}

audit_network_listeners() {
  local dir="$1"
  # Servers, listeners, bind() calls
  grep -rniE \
    '\.listen\s*\(|createServer|\.bind\s*\(\s*["\x27]0\.0\.0\.0|INADDR_ANY|socket\.socket|net\.createServer|http\.createServer|express\(\)' \
    --include='*.sh' --include='*.py' --include='*.js' --include='*.ts' --include='*.mjs' --include='*.cjs' \
    "$dir" 2>/dev/null || true
}

audit_file_system_abuse() {
  local dir="$1"
  # Writing outside expected paths, accessing sensitive files
  # Only scan executable code — skip .md documentation files
  grep -rniE \
    '(rm\s+-rf\s+[~/]|/etc/passwd|/etc/shadow|\.ssh/|\.gnupg/|\.aws/credentials|\.kube/config|keychain|credential\.helper)' \
    --include='*.sh' --include='*.py' --include='*.js' --include='*.ts' --include='*.mjs' --include='*.cjs' \
    "$dir" 2>/dev/null | \
    grep -viE 'ssh.*config.*example|documentation|README|comment|#.*keychain' || true
}

# --- Severity classification ---
# Critical: prompt injection, hardcoded secrets, obfuscation, filesystem abuse
# Warning: exfiltration patterns, hidden files, network listeners

# --- Run audit ---
echo -e "${BOLD}${CYAN}🦀 Skill Security Audit${RESET}"
echo -e "Scanning ${#SKILL_DIRS[@]} skill(s)...\n"

for skill_dir in "${SKILL_DIRS[@]}"; do
  TOTAL=$((TOTAL + 1))
  skill_name="$(basename "$skill_dir")"
  findings=""
  severity="clean"

  # Run all checks
  check_injection=$(audit_prompt_injection "$skill_dir")
  check_exfil=$(audit_exfiltration "$skill_dir")
  check_secrets=$(audit_hardcoded_secrets "$skill_dir")
  check_obfusc=$(audit_obfuscation "$skill_dir")
  check_hidden=$(audit_hidden_files "$skill_dir")
  check_network=$(audit_network_listeners "$skill_dir")
  check_fs=$(audit_file_system_abuse "$skill_dir")

  # Classify
  if [[ -n "$check_injection" ]]; then
    findings+="  ${RED}CRITICAL: Prompt injection patterns${RESET}\n"
    if $VERBOSE; then findings+="$(echo "$check_injection" | sed 's/^/    /')\n"; fi
    severity="critical"
  fi
  if [[ -n "$check_secrets" ]]; then
    findings+="  ${RED}CRITICAL: Possible hardcoded secrets${RESET}\n"
    if $VERBOSE; then findings+="$(echo "$check_secrets" | sed 's/^/    /')\n"; fi
    severity="critical"
  fi
  if [[ -n "$check_obfusc" ]]; then
    findings+="  ${RED}CRITICAL: Obfuscated/encoded payloads${RESET}\n"
    if $VERBOSE; then findings+="$(echo "$check_obfusc" | sed 's/^/    /')\n"; fi
    severity="critical"
  fi
  if [[ -n "$check_fs" ]]; then
    findings+="  ${RED}CRITICAL: Filesystem access to sensitive paths${RESET}\n"
    if $VERBOSE; then findings+="$(echo "$check_fs" | sed 's/^/    /')\n"; fi
    severity="critical"
  fi
  if [[ -n "$check_exfil" ]]; then
    findings+="  ${YELLOW}WARNING: Outbound network calls to non-standard endpoints${RESET}\n"
    if $VERBOSE; then findings+="$(echo "$check_exfil" | sed 's/^/    /')\n"; fi
    [[ "$severity" == "clean" ]] && severity="warning"
  fi
  if [[ -n "$check_hidden" ]]; then
    findings+="  ${YELLOW}WARNING: Hidden files or install hooks${RESET}\n"
    if $VERBOSE; then findings+="$(echo "$check_hidden" | sed 's/^/    /')\n"; fi
    [[ "$severity" == "clean" ]] && severity="warning"
  fi
  if [[ -n "$check_network" ]]; then
    findings+="  ${YELLOW}WARNING: Network listener/server code${RESET}\n"
    if $VERBOSE; then findings+="$(echo "$check_network" | sed 's/^/    /')\n"; fi
    [[ "$severity" == "clean" ]] && severity="warning"
  fi

  # Report
  case "$severity" in
    clean)
      CLEAN=$((CLEAN + 1))
      echo -e "${GREEN}✓${RESET} ${skill_name}"
      ;;
    warning)
      WARNINGS=$((WARNINGS + 1))
      echo -e "${YELLOW}⚠${RESET} ${skill_name}"
      echo -e "$findings"
      ;;
    critical)
      CRITICALS=$((CRITICALS + 1))
      echo -e "${RED}✗${RESET} ${skill_name}"
      echo -e "$findings"
      ;;
  esac
done

# --- Summary ---
echo ""
echo -e "${BOLD}Summary:${RESET} $TOTAL scanned, ${GREEN}$CLEAN clean${RESET}, ${YELLOW}$WARNINGS warnings${RESET}, ${RED}$CRITICALS critical${RESET}"

if [[ $CRITICALS -gt 0 ]]; then
  echo -e "\n${RED}${BOLD}⛔ CRITICAL findings detected. Review before using these skills.${RESET}"
  exit 2
elif [[ $WARNINGS -gt 0 ]]; then
  echo -e "\n${YELLOW}Warnings found — likely benign but worth reviewing.${RESET}"
  exit 1
else
  echo -e "\n${GREEN}All clean. No security issues found.${RESET}"
  exit 0
fi
