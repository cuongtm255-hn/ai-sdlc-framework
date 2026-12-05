# Unit test cho ai_sdlc.rego — chạy: conftest verify -p governance/policies/rego
package ai_sdlc.rules_test

import rego.v1

import data.ai_sdlc.rules

base_profile := {
	"framework": {"version": "0.5.0"},
	"project": {"owners": {"sponsor": "x", "tech_lead": "x", "security": "x", "ai_steward": "x"}},
	"risk": {
		"project_tier": "T2",
		"profile": "standard",
		"max_data_class": "D1",
		"contains_ai_component": false,
		"regulated_domain": [],
	},
	"adapters": ["java-spring"],
	"domain_pack": "",
	"ai_tools": [{"name": "Claude Code", "max_autonomy": "A3"}],
}

framework_docs := [
	{"path": ".ai-sdlc/adapters/java-spring/adapter.yaml", "contents": {"id": "java-spring"}},
	{"path": ".ai-sdlc/adapters/python/adapter.yaml", "contents": {"id": "python"}},
	{"path": ".ai-sdlc/domain-packs/healthcare/pack.yaml", "contents": {
		"id": "healthcare", "min_profile": "regulated",
		"min_project_tier": "T3", "min_data_class_assumed": "D3",
	}},
	{"path": ".ai-sdlc/domain-packs/ecommerce/pack.yaml", "contents": {
		"id": "ecommerce", "min_profile": "standard",
		"min_project_tier": "T2", "min_data_class_assumed": "D2",
	}},
]

mk(p) := array.concat([{"path": "project-profile.yaml", "contents": p}], framework_docs)

with_risk(changes) := object.union(base_profile, {"risk": object.union(base_profile.risk, changes)})

healthcare_ok := object.union(
	with_risk({"project_tier": "T3", "profile": "regulated", "max_data_class": "D3"}),
	{"domain_pack": "healthcare", "ai_tools": [{"name": "Claude Code", "max_autonomy": "A2"}]},
)

has_prefix(prefix) if {
	some m in rules.deny
	startswith(m, prefix)
}

test_base_profile_passes if {
	count(rules.deny) == 0 with input as mk(base_profile)
}

test_healthcare_full_floor_passes if {
	count(rules.deny) == 0 with input as mk(healthcare_ok)
}

test_missing_profile if {
	has_prefix("RULE-002..010") with input as framework_docs
}

test_rule_002_invalid_tier if {
	has_prefix("RULE-002: project_tier 'T5'") with input as mk(with_risk({"project_tier": "T5"}))
}

test_rule_003_invalid_profile if {
	has_prefix("RULE-003: profile 'strict'") with input as mk(with_risk({"profile": "strict"}))
}

test_rule_004_d4_forbidden if {
	has_prefix("RULE-004: max_data_class 'D4'") with input as mk(with_risk({"max_data_class": "D4"}))
}

test_rule_005_lite_with_ai_component if {
	has_prefix("RULE-005") with input as mk(with_risk({"profile": "lite", "contains_ai_component": true}))
}

test_rule_005_lite_allowed if {
	count(rules.deny) == 0 with input as mk(with_risk({"profile": "lite"}))
}

test_rule_006_t3_requires_regulated if {
	p := object.union(with_risk({"project_tier": "T3"}), {"ai_tools": [{"max_autonomy": "A2"}]})
	has_prefix("RULE-006") with input as mk(p)
}

test_rule_006_regulated_domain_requires_regulated if {
	has_prefix("RULE-006") with input as mk(with_risk({"regulated_domain": ["health"]}))
}

test_rule_007_autonomy_over_ceiling if {
	p := object.union(healthcare_ok, {"ai_tools": [{"max_autonomy": "A3"}]})
	"RULE-007: max_autonomy A3 vượt trần A2 của T3" in rules.deny with input as mk(p)
}

test_rule_007_invalid_autonomy if {
	p := object.union(base_profile, {"ai_tools": [{"max_autonomy": "full"}]})
	"RULE-007: max_autonomy 'full' không hợp lệ" in rules.deny with input as mk(p)
}

test_rule_008_no_adapter if {
	has_prefix("RULE-008: chưa khai báo") with input as mk(object.union(base_profile, {"adapters": []}))
}

test_rule_008_unknown_adapter if {
	p := object.union(base_profile, {"adapters": ["java-spring", "cobol"]})
	"RULE-008: adapter 'cobol' không tồn tại trong .ai-sdlc/adapters/" in rules.deny with input as mk(p)
}

test_rule_009_unknown_pack if {
	p := object.union(base_profile, {"domain_pack": "nope"})
	"RULE-009: domain_pack 'nope' không tồn tại" in rules.deny with input as mk(p)
}

test_rule_009_pack_floor_profile_and_tier if {
	p := object.union(base_profile, {"domain_pack": "healthcare"})
	"RULE-009: pack 'healthcare' yêu cầu profile ≥ regulated" in rules.deny with input as mk(p)
	"RULE-009: pack 'healthcare' yêu cầu project_tier ≥ T3" in rules.deny with input as mk(p)
}

test_rule_009_pack_data_class if {
	p := object.union(healthcare_ok, {"risk": object.union(healthcare_ok.risk, {"max_data_class": "D1"})})
	"RULE-009: pack 'healthcare' giả định dữ liệu D3 ⇒ max_data_class phải ≥ D3" in rules.deny with input as mk(p)
}

test_rule_009_ecommerce_d2_passes if {
	p := object.union(with_risk({"max_data_class": "D2"}), {"domain_pack": "ecommerce"})
	count(rules.deny) == 0 with input as mk(p)
}

test_rule_010_missing_owner if {
	# gán thẳng (không dùng object.union vì hàm này gộp sâu, giữ lại owner của base_profile)
	p := json.patch(base_profile, [{"op": "replace", "path": "/project/owners", "value": {"sponsor": "x", "tech_lead": ""}}])
	"RULE-010: owners.tech_lead chưa điền" in rules.deny with input as mk(p)
	"RULE-010: owners.security chưa điền" in rules.deny with input as mk(p)
	"RULE-010: owners.ai_steward chưa điền" in rules.deny with input as mk(p)
	not "RULE-010: owners.sponsor chưa điền" in rules.deny with input as mk(p)
}
