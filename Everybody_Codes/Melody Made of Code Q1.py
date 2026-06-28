file = open("../input").read().split("\n")

def bin_dec(bin_nums):
    decimals = []
    for b in bin_nums:
        count = len(b) - 1
        decimal = 0
        while count > -1:
            if b[count].isupper():
                decimal += 2 ** (len(b)- 1 - count)
            count -= 1
        decimals.append(decimal)
    return decimals
total = 0
for line in file:
    bin_nums = line.split(" ")
    colon = bin_nums[0].index(":")
    id = int(bin_nums[0][0:colon])
    bin_nums[0] = bin_nums[0][colon+1:]
    binary_nums = bin_dec(bin_nums)
    add_up = False
    if binary_nums[0] < binary_nums[1]:
        add_up = True
    if binary_nums[2] < binary_nums[1] and add_up:
        total += id

print(total)

