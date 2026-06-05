#!/bin/bash
# Swap the active daily-review SKILL.md to a specific variant
# Usage: ./swap-skill.sh <variant-filename>
# Example: ./swap-skill.sh iter-1-philosophy-top.md

VARIANT="$1"
WORKSPACE="/Users/minh/.openclaw/workspace"
VARIANTS_DIR="$WORKSPACE/ehoy/tasks/reviews/experiments/daily-review-formatting/skill-variants"
SKILL_TARGET="$WORKSPACE/skills/daily-review/SKILL.md"
EHOY_TARGET="$WORKSPACE/ehoy/.claude/skills/daily-review/SKILL.md"

if [ ! -f "$VARIANTS_DIR/$VARIANT" ]; then
    echo "ERROR: Variant not found: $VARIANTS_DIR/$VARIANT"
    exit 1
fi

cp "$VARIANTS_DIR/$VARIANT" "$SKILL_TARGET"
cp "$VARIANTS_DIR/$VARIANT" "$EHOY_TARGET"
echo "Swapped SKILL.md to: $VARIANT"
