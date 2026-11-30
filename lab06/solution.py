def count_by_extension(paths):
    result = {}

    for path in paths:
        file = path.split('/')[-1]
        if '.' in file:
            extension = file.rsplit('.',1)[-1].lower()
        else: extension = ''
        result[extension] = result.get(extension, 0) + 1
    return result

def deepest_path(paths):
    if not paths:
        return ""
    return min(paths, key=lambda p: (-p.count("/"), p))

def human_size(n_bytes):
    units = ['Б', "КБ", "МБ", "ГБ", "ТБ"]
    if n_bytes < 1024: return f"{int(n_bytes)} Б"
    info = float(n_bytes)
    count = 0
    while info >=1024 and count < len(units)-1:
        info = info /1024
        count +=1
    return f'{info:.1f} {units[count]}'

