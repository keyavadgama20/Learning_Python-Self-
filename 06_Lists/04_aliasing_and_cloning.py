original = [1, 2, 3]
alias = original
clone = original.copy()
alias.append(4)
clone.append(5)
print(original, alias, clone)
