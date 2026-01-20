def sound_to_code(features):
    code = []

    if features["tempo"] > 120:
        code.append("for i in range(10):")
    else:
        code.append("while True:")

    if features["volume"] > 0.05:
        code.append("    print('Loud sound detected')")
    else:
        code.append("    print('Soft sound detected')")

    return "\n".join(code)
