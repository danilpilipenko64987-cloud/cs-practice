def parse_event(line):
    if type(line) == str:
        l = line.split()
        return {'tim': l[0], 'sysmsg': l[1], 'msg': l[2:]}
    else:
        ValueError('not str')

def count_levels(lines):
    

def top_errors(lines,n):
    return
print(parse_event(input()))
