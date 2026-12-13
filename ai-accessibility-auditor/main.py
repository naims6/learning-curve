from workflows import run_audit

result = run_audit("http://example.com")

print(result["report"])

print("with model dump indent 2")
print(result["report"].model_dump_json(indent=2))

print("Human review required \n\n")
print("Human review required:", result["needs_human_review"])
