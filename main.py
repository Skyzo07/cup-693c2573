import os

TEXT = (
    "Breaking: local mug empty since noon, owner 'in meetings' till 3pm. "
    "No suspects, one witness: me. Bring coffee."
)

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(TEXT)
