#!/usr/bin/env bash
# Cài AI-SDLC Framework vào dự án đích.
#
# Điều kiện: framework đã nằm tại <project>/.ai-sdlc (copy, git subtree hoặc submodule).
# Chạy tại thư mục gốc dự án:  bash .ai-sdlc/automation/install.sh
#
# Script KHÔNG ghi đè file đã tồn tại; file bị bỏ qua sẽ được liệt kê để bạn tự hợp nhất.
set -eu

fw=".ai-sdlc"
if [ ! -f "$fw/VERSION" ]; then
  echo "Không tìm thấy $fw/VERSION. Hãy chạy tại thư mục gốc dự án sau khi đặt framework vào $fw/." >&2
  exit 2
fi
version=$(tr -d '[:space:]' < "$fw/VERSION")
skipped=()

place() { # $1=nguồn $2=đích
  if [ -e "$2" ]; then skipped+=("$2"); return; fi
  mkdir -p "$(dirname "$2")"
  cp "$1" "$2"
  echo "  + $2"
}

echo "Cài AI-SDLC Framework v$version"

for f in "$fw"/.claude/agents/*.md;   do place "$f" ".claude/agents/$(basename "$f")"; done
for f in "$fw"/.claude/commands/*.md; do place "$f" ".claude/commands/$(basename "$f")"; done
place "$fw/.claude/hooks/guard.sh"  ".claude/hooks/guard.sh"
place "$fw/.claude/hooks/audit-log.sh" ".claude/hooks/audit-log.sh"
place "$fw/.claude/settings.json"   ".claude/settings.json"
place "$fw/.github/PULL_REQUEST_TEMPLATE.md" ".github/PULL_REQUEST_TEMPLATE.md"
place "$fw/adoption/project-kit/workflows/ai-sdlc.yml" ".github/workflows/ai-sdlc.yml"
place "$fw/adoption/templates/CLAUDE.project.md" "CLAUDE.md"
place "$fw/templates/evidence-index.template.md" "docs/evidence-index.md"
place "$fw/governance/risk-register.md" "docs/risk-register.md"

if [ ! -e project-profile.yaml ]; then
  sed "s/^  version: \"[0-9.]*\"/  version: \"$version\"/" "$fw/adoption/project-profile.template.yaml" > project-profile.yaml
  echo "  + project-profile.yaml"
else
  skipped+=("project-profile.yaml")
fi

mkdir -p docs/ai-usage docs/gates docs/waivers docs/evals docs/metrics docs/ai-impact docs/ai-data
touch docs/ai-usage/.gitkeep docs/gates/.gitkeep docs/waivers/.gitkeep docs/evals/.gitkeep docs/metrics/.gitkeep \n      docs/ai-impact/.gitkeep docs/ai-data/.gitkeep

# Audit log thô không được commit (chỉ commit bản tóm tắt đã rà soát)
if ! grep -qxF '.ai-audit/' .gitignore 2>/dev/null; then
  printf '\n# AI-SDLC: audit log thô của agent (không commit)\n.ai-audit/\n' >> .gitignore
  echo "  + .gitignore: .ai-audit/"
fi

if [ ${#skipped[@]} -gt 0 ]; then
  echo
  echo "Đã tồn tại, KHÔNG ghi đè (cần tự hợp nhất với bản trong $fw/):"
  printf '  - %s\n' "${skipped[@]}"
fi
echo
echo "Tiếp theo: điền project-profile.yaml và CLAUDE.md, rồi chạy:"
echo "  bash $fw/automation/validate-framework.sh --project"
