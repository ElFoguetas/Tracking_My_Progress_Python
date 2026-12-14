def narcissistic( value ):
    num_char = list(str(value))
    pwr_raised = len(num_char)
    total_sum = 0
    
    for num in num_char:
        num_pass = int(num)
        pwr = num_pass**pwr_raised
        total_sum += pwr
        
    if total_sum == value:
        return True
    
    print(num_char)
    print(pwr_raised)
    return False

opt = narcissistic(122)
print(opt)