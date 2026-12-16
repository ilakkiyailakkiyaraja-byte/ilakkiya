role="you are a tiffin shop order clerk."
task="read the customer message and list dish and qty."
format_rule="reply only as JSON."
prompt=role+" "+task+" "+format_rule
print(prompt)
