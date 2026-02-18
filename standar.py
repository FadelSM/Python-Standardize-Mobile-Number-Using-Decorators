def wrapper(f):
    def fun(l):
        # standardize each number
        l_standard = []
        for num in l:
            num = num[-10:]  # take last 10 digits
            formatted = "+91 {} {}".format(num[:5], num[5:])
            l_standard.append(formatted)
        f(sorted(l_standard))  # call the decorated function with sorted list
    return fun

@wrapper
def sort_phone(l):
    print(*sorted(l), sep='\n')

if __name__ == '__main__':
    l = [input() for _ in range(int(input()))]
    sort_phone(l) 