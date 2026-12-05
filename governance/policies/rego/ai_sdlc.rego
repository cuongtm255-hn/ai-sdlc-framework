# AI-SDLC Framework — Policy Rules (POL-007) RULE-002..010 cho OPA/Conftest.
# Bản fallback bằng bash: automation/validate-framework.sh --project (thông điệp phải giống hệt).
# Quyết định thiết kế: docs/adr/0004-policy-engine-conftest.md
#
# Chạy (tại thư mục gốc dự án, input gộp nhiều file):
#   conftest test --combine -p .ai-sdlc/governance/policies/rego --namespace ai_sdlc.rules \
#     project-profile.yaml .ai-sdlc/domain-packs/*/pack.yaml .ai-sdlc/adapters/*/adapter.yaml
# Input là mảng [{"path": ..., "contents": ...}] do Conftest --combine tạo.
package ai_sdlc.rules

import rego.v1

# ---------------------------------------------------------------- dữ liệu vào
profile_docs := [d.contents | some d in input; regex.match(`(^|/)project-profile\.yaml$`, d.path)]

packs := {id: d.contents |
	some d in input
	m := regex.find_all_string_submatch_n(`(?:^|/)domain-packs/([^/]+)/pack\.yaml$`, d.path, 1)
	count(m) == 1
	id := m[0][1]
}

adapters_available := {id |
	some d in input
	m := regex.find_all_string_submatch_n(`(?:^|/)adapters/([^/]+)/adapter\.yaml$`, d.path, 1)
	count(m) == 1
	id := m[0][1]
}

profile := profile_docs[0] if count(profile_docs) == 1

risk := object.get(profile, "risk", {})

str(x) := "" if x == null

str(x) := sprintf("%v", [x]) if x != null

tier := str(object.get(risk, "project_tier", ""))

profile_name := str(object.get(risk, "profile", ""))

data_class := str(object.get(risk, "max_data_class", ""))

# Số thứ tự của T/D/A (giống bash: chữ cái + 1 chữ số; không khớp → 0)
level(s, prefix) := to_number(substring(s, 1, 1)) if regex.match(sprintf(`^%s[0-9]$`, [prefix]), s)

level(s, prefix) := 0 if not regex.match(sprintf(`^%s[0-9]$`, [prefix]), s)

tn := level(tier, "T")

dn := level(data_class, "D")

rank_profile(p) := r if {
	ranks := {"lite": 1, "standard": 2, "regulated": 3}
	r := object.get(ranks, p, 0)
}

regulated_domain := object.get(risk, "regulated_domain", [])

regdom_empty if regulated_domain == null

regdom_empty if count(regulated_domain) == 0

ai_component_absent if object.get(risk, "contains_ai_component", null) in {false, "false"}

autonomy_ceiling := c if {
	ceilings := {1: 3, 2: 3, 3: 2, 4: 1}
	c := object.get(ceilings, tn, 3)
}

# ---------------------------------------------------------------- luật
deny contains "RULE-002..010: không có (hoặc có nhiều hơn một) project-profile.yaml trong input" if {
	count(profile_docs) != 1
}

deny contains sprintf("RULE-002: project_tier '%s' không hợp lệ", [tier]) if {
	profile
	not regex.match(`^T[1-4]$`, tier)
}

deny contains sprintf("RULE-003: profile '%s' không hợp lệ", [profile_name]) if {
	profile
	not profile_name in {"lite", "standard", "regulated"}
}

deny contains sprintf("RULE-004: max_data_class '%s' không hợp lệ (D4 bị cấm)", [data_class]) if {
	profile
	not regex.match(`^D[0-3]$`, data_class)
}

lite_allowed if {
	tn <= 2
	dn <= 1
	ai_component_absent
	regdom_empty
}

deny contains "RULE-005: profile lite yêu cầu Tier ≤ T2, dữ liệu ≤ D1, không có thành phần AI, regulated_domain rỗng" if {
	profile_name == "lite"
	not lite_allowed
}

requires_regulated if tn >= 3

requires_regulated if dn >= 3

requires_regulated if {
	profile
	not regdom_empty
}

deny contains "RULE-006: Tier ≥ T3 / dữ liệu D3 / lĩnh vực quy định ⇒ profile phải là regulated" if {
	requires_regulated
	profile_name != "regulated"
}

autonomy_values contains a if {
	some tool in object.get(profile, "ai_tools", [])
	a := str(object.get(tool, "max_autonomy", ""))
}

deny contains sprintf("RULE-007: max_autonomy '%s' không hợp lệ", [a]) if {
	some a in autonomy_values
	not regex.match(`^A[0-9]$`, a)
}

deny contains sprintf("RULE-007: max_autonomy %s vượt trần A%d của %s", [a, autonomy_ceiling, tier]) if {
	some a in autonomy_values
	regex.match(`^A[0-9]$`, a)
	level(a, "A") > autonomy_ceiling
}

declared_adapters := [str(a) | some a in object.get(profile, "adapters", [])]

deny contains "RULE-008: chưa khai báo adapter nào" if {
	profile
	count(declared_adapters) == 0
}

deny contains sprintf("RULE-008: adapter '%s' không tồn tại trong .ai-sdlc/adapters/", [a]) if {
	some a in declared_adapters
	not a in adapters_available
}

pack_id := str(object.get(profile, "domain_pack", ""))

deny contains sprintf("RULE-009: domain_pack '%s' không tồn tại", [pack_id]) if {
	pack_id != ""
	not packs[pack_id]
}

pack := packs[pack_id] if pack_id != ""

deny contains sprintf("RULE-009: pack '%s' yêu cầu profile ≥ %s", [pack_id, minp]) if {
	minp := str(object.get(pack, "min_profile", ""))
	rank_profile(profile_name) < rank_profile(minp)
}

deny contains sprintf("RULE-009: pack '%s' yêu cầu project_tier ≥ T%d", [pack_id, mint]) if {
	mint := level(str(object.get(pack, "min_project_tier", "")), "T")
	tn < mint
}

deny contains sprintf("RULE-009: pack '%s' giả định dữ liệu D%d ⇒ max_data_class phải ≥ D%d", [pack_id, mind, mind]) if {
	mind := level(str(object.get(pack, "min_data_class_assumed", "")), "D")
	dn < mind
}

required_owners := ["sponsor", "tech_lead", "security", "ai_steward"]

deny contains sprintf("RULE-010: owners.%s chưa điền", [o]) if {
	profile
	owners := object.get(object.get(profile, "project", {}), "owners", {})
	some o in required_owners
	str(object.get(owners, o, "")) == ""
}
