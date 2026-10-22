def parse_student(line):
    parts=[part.strip() for part in line.strip().split(',')]
    if len(parts)!=2: raise ValueError('字段数量必须为2')
    name,raw=parts
    if not name: raise ValueError('姓名不能为空')
    try: score=int(raw)
    except ValueError as e: raise ValueError('成绩必须为整数') from e
    if not 0<=score<=100: raise ValueError('成绩须在0到100之间')
    return {'name':name,'score':score}
