token_file = '.token_storage'
with open(token_file, 'r') as f:
    token = f.read().strip()
NEGATIVE_TOKENS = [
    "negative_token123",
    "",
    " ",
    "a" * 500,
    " ' OR '1'='1 ",
    f"{token} ",
    token[0:14],
    True,
    None,
    123,
    {},
    [],
    (),
    "<script>alert(1)</script>"
]
