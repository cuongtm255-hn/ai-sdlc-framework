#!/usr/bin/env bash
# Kiểm tra tuân thủ của AI-SDLC Framework.
#
# Dùng:
#   bash automation/validate-framework.sh                      # trong repo framework
#   bash .ai-sdlc/automation/validate-framework.sh --project   # tại thư mục gốc dự án đích
#
# Chế độ --project thi hành các luật RULE-xxx (governance/policies/policy-rules.md).
# Quét secrets ở đây chỉ là lớp tối thiểu; dự án nên chạy thêm gitleaks/trufflehog trong CI.
set -u

mode="framework"
[ "${1:-}" = "--project" ] && mode="project"

script_dir="$(cd "$(dirname "$0")" && pwd)"
fw_root="$(cd "$script_dir/.." && pwd)"
if [ "$mode" = "framework" ]; then cd "$fw_root" || exit 2; fi

fail=0
err() { echo "  ✗ $1"; fail=1; }

# ---------------------------------------------------------------------------
echo "== 1. File/thư mục bắt buộc ($mode) =="
if [ "$mode" = "framework" ]; then
  required=(
    README.md CLAUDE.md VERSION CHANGELOG.md
    governance/README.md governance/roles-raci.md governance/risk-register.md
    governance/compliance-mapping.md governance/metrics.md
    governance/policies/ai-policy.md governance/policies/data-classification.md
    governance/policies/risk-tiering.md governance/policies/autonomy-levels.md
    governance/policies/tailoring.md governance/policies/agent-contract.md
    governance/policies/policy-rules.md
    governance/exceptions/README.md governance/audit/README.md
    lifecycle/00-initiation/README.md lifecycle/01-requirements/README.md lifecycle/02-design/README.md
    lifecycle/03-implementation/README.md lifecycle/04-verification/README.md lifecycle/05-release/README.md
    lifecycle/06-operations/README.md lifecycle/07-retirement/README.md
    templates/ai-system-inventory.template.md templates/ai-impact-assessment.template.md templates/ai-data-card.template.md
    quality-gates/README.md templates/README.md prompts/README.md evals/README.md evals/selftest.sh evals/_lib/results.py
    evals/test-effectiveness/run.py evals/prompt-injection/run.py
    adapters/README.md domain-packs/README.md
    .claude/settings.json .claude/README.md .claude/hooks/guard.sh .claude/hooks/audit-log.sh .claude/agents .claude/commands
    .github/PULL_REQUEST_TEMPLATE.md .github/workflows/validate.yml
    automation/install.sh automation/check-pr-disclosure.sh automation/audit-summary.sh automation/install-conftest.sh
    automation/metrics.py automation/tests/metrics_test.py
    automation/compliance-check.py automation/tests/compliance_test.py governance/compliance/README.md
    automation/contract-check.py automation/tests/contract_test.py adoption/pilot/README.md templates/pilot-report.template.md
    automation/release.py automation/tests/release_test.py automation/pilot-readiness.py automation/pilot-compare.py
    automation/tests/pilot_test.py templates/security-policy.template.md .github/workflows/release.yml automation/new-doc.py automation/tests/e2e-install.sh
    governance/policies/rego/ai_sdlc.rego governance/policies/rego/ai_sdlc_test.rego
    adoption/ADOPTION-GUIDE.md adoption/project-profile.template.yaml
    adoption/templates/CLAUDE.project.md adoption/project-kit/workflows/ai-sdlc.yml
    docs/framework-governance.md docs/glossary.md docs/adr
  )
else
  required=(
    .ai-sdlc/VERSION project-profile.yaml CLAUDE.md
    .claude/settings.json .claude/hooks/guard.sh .claude/hooks/audit-log.sh
    .github/PULL_REQUEST_TEMPLATE.md
    docs/evidence-index.md docs/risk-register.md docs/ai-usage docs/gates docs/waivers docs/evals
  )
fi
for p in "${required[@]}"; do
  [ -e "$p" ] || err "thiếu: $p"
done

if [ "$mode" = "framework" ]; then
  for d in adapters/*/; do
    for f in adapter.yaml README.md claude-rules.md; do [ -f "$d$f" ] || err "adapter thiếu: $d$f"; done
    id=$(basename "$d")
    grep -Eq "^id:[[:space:]]*$id[[:space:]]*$" "${d}adapter.yaml" 2>/dev/null || err "${d}adapter.yaml: id phải là '$id'"
  done
  for d in domain-packs/*/; do
    for f in pack.yaml README.md; do [ -f "$d$f" ] || err "domain pack thiếu: $d$f"; done
    grep -Eq '^min_profile:[[:space:]]*(lite|standard|regulated)' "${d}pack.yaml" 2>/dev/null || err "${d}pack.yaml: min_profile không hợp lệ"
    grep -Eq '^min_project_tier:[[:space:]]*T[1-4]' "${d}pack.yaml" 2>/dev/null || err "${d}pack.yaml: min_project_tier không hợp lệ"
    grep -Eq '^min_data_class_assumed:[[:space:]]*D[0-3][[:space:]]*$' "${d}pack.yaml" 2>/dev/null || err "${d}pack.yaml: min_data_class_assumed không hợp lệ (D0–D3)"
  done
fi

# ---------------------------------------------------------------------------
echo "== 2. Link tương đối & anchor trong *.md =="
# Slug kiểu GitHub (chính xác với tiêu đề ASCII và chữ thường có dấu)
slugify() {
  printf '%s' "$1" | tr 'A-Z' 'a-z' \
    | sed -E 's/[][!"#$%&'"'"'()*+,./:;<=>?@\\^`{|}~]//g; s/—|–|·//g; s/ /-/g'
}
has_anchor() { # $1=file $2=anchor
  local h
  while IFS= read -r h; do
    [ "$(slugify "$h")" = "$2" ] && return 0
  done < <(grep -E '^#{1,6} ' "$1" | sed -E 's/^#{1,6} +//; s/ +$//')
  return 1
}

if [ "$mode" = "framework" ]; then
  md_files() { find . -name '*.md' -not -path './.git/*' -print0; }
else
  md_files() { find . -name '*.md' -not -path './.git/*' -not -path './.ai-sdlc/*' \
               -not -path '*/node_modules/*' -print0; }
fi

while IFS= read -r -d '' f; do
  dir=$(dirname "$f")
  while IFS= read -r target; do
    case "$target" in http*|mailto:*|"") continue ;; esac
    path="${target%%#*}"
    anchor=""
    [ "$path" != "$target" ] && anchor="${target#*#}"
    if [ -z "$path" ]; then dest="$f"; else dest="$dir/$path"; fi
    if [ ! -e "$dest" ]; then err "$f → link gãy: $target"; continue; fi
    if [ -n "$anchor" ] && [ -f "$dest" ]; then
      has_anchor "$dest" "$anchor" || err "$f → anchor không tồn tại: $target"
    fi
  done < <(grep -o '\]([^)]*)' "$f" | sed 's/^](//; s/)$//')
done < <(md_files)

# ---------------------------------------------------------------------------
if [ "$mode" = "framework" ]; then
  echo "== 3. Version, header tài liệu, Agent Contract =="
  grep -Eq '^[0-9]+\.[0-9]+\.[0-9]+$' VERSION || err "VERSION không phải SemVer"
  tpl_ver=$(grep -E '^\s*version:' adoption/project-profile.template.yaml | head -1 | grep -oE '[0-9]+\.[0-9]+\.[0-9]+')
  [ "$tpl_ver" = "$(cat VERSION)" ] || err "project-profile.template.yaml version ($tpl_ver) ≠ VERSION"

  while IFS= read -r -d '' f; do
    head -6 "$f" | grep -q '\*\*Owner:\*\*' || err "$f thiếu **Owner:**"
    head -6 "$f" | grep -q 'Trạng thái:' || err "$f thiếu Trạng thái"
    head -6 "$f" | grep -q '\*\*Version:\*\*' || err "$f thiếu **Version:**"
  done < <(find governance lifecycle quality-gates prompts evals adoption docs templates/README.md \
              adapters domain-packs \
            -name '*.md' -not -path 'docs/adr/*' -not -path 'adoption/templates/*' \
            -not -name 'claude-rules.md' -print0)

  PYB=$(command -v python3 || command -v python)
  if [ -n "$PYB" ]; then
    "$PYB" -B automation/compliance-check.py || err "ma trận tuân thủ (governance/compliance) có lỗi"
    "$PYB" -B automation/contract-check.py || err "hợp đồng adapter/domain pack (ADR-0006) có lỗi"
  else
    err "cần Python 3 để kiểm tra ma trận tuân thủ"
  fi

  for a in .claude/agents/*.md; do
    name=$(grep -E '^name:' "$a" | head -1 | sed -E 's/^name:[[:space:]]*//')
    [ -n "$name" ] || { err "$a thiếu name"; continue; }
    grep -Eq '^tools:' "$a" || err "$a thiếu tools (AC-2)"
    grep -q "\`$name\`" governance/policies/agent-contract.md || err "agent '$name' chưa đăng ký trong agent-contract.md (§2)"
  done
fi

# ---------------------------------------------------------------------------
if [ "$mode" = "project" ]; then
  echo "== 3. Policy rules trên project-profile.yaml =="
  P=project-profile.yaml
  # Lấy giá trị của key đầu tiên khớp (bỏ comment, dấu nháy, khoảng trắng)
  get() { grep -E "^[[:space:]]*$1:" "$P" 2>/dev/null | head -1 \
            | sed -E "s/^[[:space:]]*$1:[[:space:]]*//; s/[[:space:]]+#.*$//; s/^\"//; s/\"$//; s/[[:space:]]+$//"; }
  rank_profile() { case "$1" in lite) echo 1;; standard) echo 2;; regulated) echo 3;; *) echo 0;; esac; }

  fw_ver=$(tr -d '[:space:]' < .ai-sdlc/VERSION 2>/dev/null)
  [ "$(get version)" = "$fw_ver" ] || err "RULE-001: framework.version ($(get version)) ≠ .ai-sdlc/VERSION ($fw_ver)"

  # RULE-002..010: engine Conftest (Rego) hoặc fallback bash — docs/adr/0004-policy-engine-conftest.md
  engine=${AI_SDLC_POLICY_ENGINE:-auto}
  CONFTEST=${CONFTEST:-conftest}
  case "$engine" in
    auto) if command -v "$CONFTEST" >/dev/null 2>&1; then engine=conftest; else engine=bash; fi ;;
    conftest|bash) ;;
    *) err "AI_SDLC_POLICY_ENGINE='$engine' không hợp lệ (auto|conftest|bash)"; engine=bash ;;
  esac
  echo "   (policy engine: $engine)"
fi

if [ "$mode" = "project" ] && [ "$engine" = "conftest" ]; then
  if ! command -v "$CONFTEST" >/dev/null 2>&1; then
    err "RULE-002..010: AI_SDLC_POLICY_ENGINE=conftest nhưng không tìm thấy '$CONFTEST'"
  else
    out=$("$CONFTEST" test --no-color --combine -p .ai-sdlc/governance/policies/rego --namespace ai_sdlc.rules \
            project-profile.yaml .ai-sdlc/domain-packs/*/pack.yaml .ai-sdlc/adapters/*/adapter.yaml 2>&1); rc=$?
    found=0
    while IFS= read -r line; do
      found=1; err "${line#*ai_sdlc.rules - }"
    done < <(printf '%s\n' "$out" | grep -E '^FAIL - ' | sed -E 's/[[:space:]]+$//')
    [ "$rc" -ne 0 ] && [ "$found" -eq 0 ] && err "RULE-002..010: conftest lỗi: $(printf '%s' "$out" | head -3)"
  fi
fi

if [ "$mode" = "project" ] && [ "$engine" = "bash" ]; then
  tier=$(get project_tier); profile=$(get profile); data=$(get max_data_class)
  ai_comp=$(get contains_ai_component); regdom=$(get regulated_domain)
  [[ "$tier" =~ ^T[1-4]$ ]] || err "RULE-002: project_tier '$tier' không hợp lệ"
  [[ "$profile" =~ ^(lite|standard|regulated)$ ]] || err "RULE-003: profile '$profile' không hợp lệ"
  [[ "$data" =~ ^D[0-3]$ ]] || err "RULE-004: max_data_class '$data' không hợp lệ (D4 bị cấm)"

  tn=${tier#T}; dn=${data#D}
  [[ "$tn" =~ ^[0-9]$ ]] || tn=0
  [[ "$dn" =~ ^[0-9]$ ]] || dn=0
  regdom_empty=1; [[ "$regdom" =~ ^\[[[:space:]]*\]$ || -z "$regdom" ]] || regdom_empty=0

  if [ "$profile" = "lite" ]; then
    { [ "$tn" -le 2 ] && [ "$dn" -le 1 ] && [ "$ai_comp" = "false" ] && [ "$regdom_empty" -eq 1 ]; } \
      || err "RULE-005: profile lite yêu cầu Tier ≤ T2, dữ liệu ≤ D1, không có thành phần AI, regulated_domain rỗng"
  fi
  if [ "$tn" -ge 3 ] || [ "$dn" -ge 3 ] || [ "$regdom_empty" -eq 0 ]; then
    [ "$profile" = "regulated" ] || err "RULE-006: Tier ≥ T3 / dữ liệu D3 / lĩnh vực quy định ⇒ profile phải là regulated"
  fi

  case "$tn" in 1|2) amax=3;; 3) amax=2;; 4) amax=1;; *) amax=3;; esac
  while IFS= read -r a; do
    an=${a#A}
    [[ "$an" =~ ^[0-9]$ ]] || { err "RULE-007: max_autonomy '$a' không hợp lệ"; continue; }
    [ "$an" -le "$amax" ] || err "RULE-007: max_autonomy $a vượt trần A$amax của $tier"
  done < <(grep -E '^[[:space:]]*max_autonomy:' "$P" | sed -E 's/.*max_autonomy:[[:space:]]*"?([^" #]*)"?.*/\1/')

  adapters=$(get adapters | tr -d '[]" ' | tr ',' ' ')
  [ -n "$adapters" ] || err "RULE-008: chưa khai báo adapter nào"
  for ad in $adapters; do
    [ -f ".ai-sdlc/adapters/$ad/adapter.yaml" ] || err "RULE-008: adapter '$ad' không tồn tại trong .ai-sdlc/adapters/"
  done

  pack=$(get domain_pack)
  if [ -n "$pack" ]; then
    pf=".ai-sdlc/domain-packs/$pack/pack.yaml"
    if [ ! -f "$pf" ]; then
      err "RULE-009: domain_pack '$pack' không tồn tại"
    else
      minp=$(grep -E '^min_profile:' "$pf" | sed -E 's/^min_profile:[[:space:]]*//')
      mint=$(grep -E '^min_project_tier:' "$pf" | sed -E 's/^min_project_tier:[[:space:]]*T//')
      [ "$(rank_profile "$profile")" -ge "$(rank_profile "$minp")" ] || err "RULE-009: pack '$pack' yêu cầu profile ≥ $minp"
      [ "$tn" -ge "$mint" ] || err "RULE-009: pack '$pack' yêu cầu project_tier ≥ T$mint"
      mind=$(grep -E '^min_data_class_assumed:' "$pf" | sed -E 's/^min_data_class_assumed:[[:space:]]*D//; s/[[:space:]]+$//')
      if [[ "$mind" =~ ^[0-9]$ ]]; then
        [ "$dn" -ge "$mind" ] || err "RULE-009: pack '$pack' giả định dữ liệu D$mind ⇒ max_data_class phải ≥ D$mind"
      fi
    fi
  fi

  for o in sponsor tech_lead security ai_steward; do
    [ -n "$(get "$o")" ] || err "RULE-010: owners.$o chưa điền"
  done
fi

if [ "$mode" = "project" ]; then
  grep -q 'guard.sh' .claude/settings.json 2>/dev/null || err "RULE-011: .claude/settings.json chưa khai báo hook guard.sh"
  grep -q 'audit-log.sh' .claude/settings.json 2>/dev/null || err "RULE-012: .claude/settings.json chưa khai báo hook audit-log.sh"
  grep -qE '^/?\.ai-audit/?$' .gitignore 2>/dev/null || err "RULE-012: .gitignore chưa loại trừ .ai-audit/"
fi

# ---------------------------------------------------------------------------
echo "== 4. Quét chuỗi giống secret (tối thiểu) =="
patterns='AKIA[0-9A-Z]{16}|-----BEGIN [A-Z ]*PRIVATE KEY-----|gh[pousr]_[A-Za-z0-9]{36}|github_pat_[A-Za-z0-9_]{60,}|xox[baprs]-[A-Za-z0-9-]{10,}|AIza[0-9A-Za-z_-]{35}|sk-ant-[A-Za-z0-9_-]{20,}|sk-[A-Za-z0-9]{40,}'
if grep -rEnl --exclude-dir=.git --exclude-dir=node_modules --exclude=validate-framework.sh "$patterns" . 2>/dev/null; then
  err "phát hiện chuỗi giống secret (xem file ở trên)"
fi

if [ "$fail" -eq 0 ]; then echo "✔ OK"; else echo "✘ Có lỗi"; fi
exit "$fail"
