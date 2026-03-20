def caesar_encrypt(text: str, shift: int)-> str:
    normalized_shift = shift % 26
    result: list[str] = []

    for char in text:
        if "A" <= char <= "Z":
            base = ord("A")
            new_code = (ord(char) - base + normalized_shift) % 26 + base
            result.append(chr(new_code))
        elif "a" <= char <= "z":
            base = ord("a")
            new_code = (ord(char) - base + normalized_shift) % 26 + base
            result.append(chr(new_code))
        else:
            result.append(char)

    return "".join(result)

def caesar_decrypt(text: str, shift: int)-> str:
    return caesar_encrypt(text, -shift)

def caesar_crack(ciphertext: str)-> list[tuple[int, str]]:
    return [(shift, caesar_decrypt(ciphertext, shift)) for shift in range(26)]

def vigenere_encrypt(text: str, key: str)-> str:
    if not key:
        raise ValueError("Ключ не должен быть пустым.")

    result: list[str] = []
    key_index = 0

    for char in text:
        if "A" <= char <= "Z":
            key_char = key[key_index % len(key)]
            key_shift = _key_char_shift(key_char)
            base = ord("A")
            new_code = (ord(char) - base + key_shift) % 26 + base
            result.append(chr(new_code))
            key_index += 1
        elif "a" <= char <= "z":
            key_char = key[key_index % len(key)]
            key_shift = _key_char_shift(key_char)
            base = ord("a")
            new_code = (ord(char) - base + key_shift) % 26 + base
            result.append(chr(new_code))
            key_index += 1
        else:
            result.append(char)

    return "".join(result)

def vigenere_decrypt(text: str, key: str)-> str:
    if not key:
        raise ValueError("Ключ не должен быть пустым.")

    result: list[str] = []
    key_index = 0

    for char in text:
        if "A" <= char <= "Z":
            key_char = key[key_index % len(key)]
            key_shift = _key_char_shift(key_char)
            base = ord("A")
            new_code = (ord(char) - base - key_shift) % 26 + base
            result.append(chr(new_code))
            key_index += 1
        elif "a" <= char <= "z":
            key_char = key[key_index % len(key)]
            key_shift = _key_char_shift(key_char)
            base = ord("a")
            new_code = (ord(char) - base - key_shift) % 26 + base
            result.append(chr(new_code))
            key_index += 1
        else:
            result.append(char)

    return "".join(result)

def xor_encrypt(data: bytes, key: bytes)-> bytes:
    if not key:
        raise ValueError("Ключ не должен быть пустым.")

    return bytes(byte ^ key[i % len(key)] for i, byte in enumerate(data))

def xor_decrypt(data: bytes, key: bytes)-> bytes:
    return xor_encrypt(data, key)

def _key_char_shift(char: str) -> int:
    if "A" <= char <= "Z":
        return ord(char) - ord("A")
    if "a" <= char <= "z":
        return ord(char) - ord("a")
    return ord(char) % 26