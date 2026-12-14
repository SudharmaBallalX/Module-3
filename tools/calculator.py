def calculator(expression):
    allowed = set("0123456789+-*/(). ")

    if not expression or not set(expression) <= allowed:
        return "Invalid mathematical expression"

    try:
        result = eval(expression, {"__builtins__": {}}, {})
        return str(result)
    except Exception:
        return "Calculation error"