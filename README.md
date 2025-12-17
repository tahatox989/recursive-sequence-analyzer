def recursive_term(n):
    if n == 1:
        return 1
    elif n == 2:
        return 4
    else:
        return recursive_term(n-1) + 3 * recursive_term(n-2)

def generate_sequence(n):
    output_list = []
    for i in range(1, n+1):
        output_list.append(recursive_term(i))
    return output_list

n = int(input("Enter number of terms: "))
print(generate_sequence(n))
