letter = '''Dear <|Name|>,
            You are selected! 
            <|Data|>'''\

print(letter.replace("<|Name|>", "Abhishek").replace("<|Data|>","13 December 2026"))