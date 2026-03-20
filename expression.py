def tokenize(expression: str) -> list[str]:
    tokens: list[str] = []
    i = 0
    while i < len(expression):
        ch = expression[i]
        if ch.isspace():
            i += 1
            continue
        if ch in "+-*/()":
            tokens.append(ch)
            i += 1
            continue
        if ch.isdigit() or ch == ".":
            start = i
            dot_count = 0
            while i < len(expression) and (expression[i].isdigit() or expression[i] == "."):
                if expression[i] == ".":
                    dot_count += 1
                    if dot_count > 1:
                        raise ValueError("Некорректное число")
                i += 1
            num = expression[start:i]
            if num == ".":
                raise ValueError("Некорректное число")
            tokens.append(num)
            continue
        raise ValueError(f"Недопустимый символ: {ch}")
    return tokens

def validate(expression: str) -> bool:
    try:
        tokens = tokenize(expression)
    except ValueError:
        return False

    if not tokens:
        return False

    balance = 0
    prev_type = "start"

    for token in tokens:
        if token == "(":
            if prev_type in {"number", "rparen"}:
                return False
            balance += 1
            prev_type = "lparen"
        elif token == ")":
            if balance == 0:
                return False
            if prev_type in {"operator", "lparen", "start"}:
                return False
            balance -= 1
            prev_type = "rparen"
        elif token in {"+", "*", "/"}:
            if prev_type not in {"number", "rparen"}:
                return False
            prev_type = "operator"
        elif token == "-":
            if prev_type in {"number", "rparen"}:
                prev_type = "operator"
            else:
                prev_type = "operator"
        else:
            if prev_type in {"number", "rparen"}:
                return False
            prev_type = "number"

    if balance != 0:
        return False
    if prev_type in {"operator", "lparen", "start"}:
        return False
    return True

def evaluate(expression: str) -> float:
    if not validate(expression):
        raise ValueError("Некорректное выражение")

    tokens = tokenize(expression)
    values: list[float] = []
    ops: list[str] = []

    precedence = {"u-": 3, "*": 2, "/": 2, "+": 1, "-": 1}
    right_associative = {"u-"}

    def apply_op(op: str) -> None:
        if op == "u-":
            if not values:
                raise ValueError("Некорректное выражение")
            values.append(-values.pop())
            return

        if len(values) < 2:
            raise ValueError("Некорректное выражение")
        b = values.pop()
        a = values.pop()
        if op == "+":
            values.append(a + b)
        elif op == "-":
            values.append(a - b)
        elif op == "*":
            values.append(a * b)
        elif op == "/":
            if b == 0:
                raise ZeroDivisionError("Деление на ноль недопустимо")
            values.append(a / b)
        else:
            raise ValueError("Неизвестный оператор")

    prev_type = "start"
    for token in tokens:
        if token == "(":
            ops.append(token)
            prev_type = "lparen"
        elif token == ")":
            while ops and ops[-1] != "(":
                apply_op(ops.pop())
            ops.pop()
            prev_type = "rparen"
        elif token in {"+", "-", "*", "/"}:
            op = token
            if token == "-" and prev_type in {"start", "operator", "lparen"}:
                op = "u-"

            while ops and ops[-1] != "(":
                top = ops[-1]
                if precedence[top] > precedence[op] or (
                    precedence[top] == precedence[op] and op not in right_associative
                ):
                    apply_op(ops.pop())
                else:
                    break
            ops.append(op)
            prev_type = "operator"
        else:
            values.append(float(token))
            prev_type = "number"

    while ops:
        apply_op(ops.pop())

    if len(values) != 1:
        raise ValueError("Некорректное выражение")
    return values[0]